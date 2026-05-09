#!/usr/bin/env node
/**
 * Render Excalidraw JSON to PNG using Playwright + headless Chromium.
 *
 * Usage:
 *   node render_excalidraw.js <path-to-file.excalidraw> [--output path.png] [--scale 2] [--width 1920]
 *
 * First-time setup:
 *   cd .claude/skills/excalidraw-diagram/references
 *   npm install
 *   npx playwright install chromium
 */

const fs = require('fs');
const path = require('path');

function validateExcalidraw(data) {
  const errors = [];
  if (data.type !== 'excalidraw') {
    errors.push(`Expected type 'excalidraw', got '${data.type}'`);
  }
  if (!('elements' in data)) {
    errors.push("Missing 'elements' array");
  } else if (!Array.isArray(data.elements)) {
    errors.push("'elements' must be an array");
  } else if (data.elements.length === 0) {
    errors.push("'elements' array is empty — nothing to render");
  }
  return errors;
}

function computeBoundingBox(elements) {
  let minX = Infinity, minY = Infinity, maxX = -Infinity, maxY = -Infinity;

  for (const el of elements) {
    if (el.isDeleted) continue;
    const x = el.x || 0;
    const y = el.y || 0;
    const w = el.width || 0;
    const h = el.height || 0;

    if ((el.type === 'arrow' || el.type === 'line') && el.points) {
      for (const [px, py] of el.points) {
        minX = Math.min(minX, x + px);
        minY = Math.min(minY, y + py);
        maxX = Math.max(maxX, x + px);
        maxY = Math.max(maxY, y + py);
      }
    } else {
      minX = Math.min(minX, x);
      minY = Math.min(minY, y);
      maxX = Math.max(maxX, x + Math.abs(w));
      maxY = Math.max(maxY, y + Math.abs(h));
    }
  }

  if (minX === Infinity) return [0, 0, 800, 600];
  return [minX, minY, maxX, maxY];
}

async function render(excalidrawPath, outputPath = null, scale = 2, maxWidth = 1920) {
  let chromium;
  try {
    ({ chromium } = require('playwright'));
  } catch {
    console.error('ERROR: playwright not installed.');
    console.error('Run: cd .claude/skills/excalidraw-diagram/references && npm install && npx playwright install chromium');
    process.exit(1);
  }

  const raw = fs.readFileSync(excalidrawPath, 'utf-8');

  let data;
  try {
    data = JSON.parse(raw);
  } catch (e) {
    console.error(`ERROR: Invalid JSON in ${excalidrawPath}: ${e.message}`);
    process.exit(1);
  }

  const errors = validateExcalidraw(data);
  if (errors.length > 0) {
    console.error('ERROR: Invalid Excalidraw file:');
    for (const err of errors) console.error(`  - ${err}`);
    process.exit(1);
  }

  const elements = data.elements.filter(e => !e.isDeleted);
  const [minX, minY, maxX, maxY] = computeBoundingBox(elements);
  const padding = 80;
  const vpWidth = Math.min(Math.floor(maxX - minX + padding * 2), maxWidth);
  const vpHeight = Math.max(Math.floor(maxY - minY + padding * 2), 600);

  if (outputPath === null) {
    outputPath = excalidrawPath.replace(/\.excalidraw$/, '.png');
    if (outputPath === excalidrawPath) outputPath = excalidrawPath + '.png';
  }

  const templatePath = path.join(__dirname, 'render_template.html');
  if (!fs.existsSync(templatePath)) {
    console.error(`ERROR: Template not found at ${templatePath}`);
    process.exit(1);
  }

  let browser;
  try {
    browser = await chromium.launch({ headless: true });
  } catch (e) {
    if (e.message.includes("Executable doesn't exist") || e.message.includes('browserType.launch')) {
      console.error('ERROR: Chromium not installed for Playwright.');
      console.error('Run: cd .claude/skills/excalidraw-diagram/references && npx playwright install chromium');
      process.exit(1);
    }
    throw e;
  }

  try {
    const page = await browser.newPage({
      viewport: { width: vpWidth, height: vpHeight },
      deviceScaleFactor: scale,
    });

    await page.goto(`file://${templatePath}`);
    await page.waitForFunction('window.__moduleReady === true', { timeout: 30000 });

    const result = await page.evaluate((jsonData) => window.renderDiagram(jsonData), data);
    if (!result || !result.success) {
      const errorMsg = result ? result.error : 'renderDiagram returned null';
      console.error(`ERROR: Render failed: ${errorMsg}`);
      await browser.close();
      process.exit(1);
    }

    await page.waitForFunction('window.__renderComplete === true', { timeout: 15000 });

    const svgEl = await page.$('#root svg');
    if (!svgEl) {
      console.error('ERROR: No SVG element found after render.');
      await browser.close();
      process.exit(1);
    }

    await svgEl.screenshot({ path: outputPath });
  } finally {
    await browser.close();
  }

  return outputPath;
}

function parseArgs() {
  const args = process.argv.slice(2);
  if (args.length === 0 || args[0] === '--help' || args[0] === '-h') {
    console.log('Usage: node render_excalidraw.js <input.excalidraw> [--output path.png] [--scale 2] [--width 1920]');
    process.exit(args.length === 0 ? 1 : 0);
  }

  let input = null, output = null, scale = 2, width = 1920;
  for (let i = 0; i < args.length; i++) {
    if (args[i] === '--output' || args[i] === '-o') output = args[++i];
    else if (args[i] === '--scale' || args[i] === '-s') scale = parseInt(args[++i], 10);
    else if (args[i] === '--width' || args[i] === '-w') width = parseInt(args[++i], 10);
    else if (!input) input = args[i];
  }
  return { input, output, scale, width };
}

async function main() {
  const { input, output, scale, width } = parseArgs();
  if (!fs.existsSync(input)) {
    console.error(`ERROR: File not found: ${input}`);
    process.exit(1);
  }
  const pngPath = await render(input, output, scale, width);
  console.log(pngPath);
}

main().catch(e => {
  console.error(`ERROR: ${e.message}`);
  process.exit(1);
});
