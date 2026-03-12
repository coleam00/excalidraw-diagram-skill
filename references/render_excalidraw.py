"""Render Excalidraw JSON to PNG using Playwright + headless Chromium.

Usage:
    cd references
    uv run python render_excalidraw.py <path-to-file.excalidraw> [--output path.png] [--scale 2] [--width 1920]

First-time setup:
    cd references
    uv sync
    uv run playwright install chromium
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

# Import the bounding box utility
try:
    from utils.bounds import calculate_excalidraw_bounds
    from utils.collisions import detect_collisions
except ImportError:
    # Fallback if running from a context where utils is not in path
    sys.path.append(str(Path(__file__).parent))
    from utils.bounds import calculate_excalidraw_bounds
    from utils.collisions import detect_collisions


def validate_excalidraw(data: dict) -> list[str]:
    """Validate Excalidraw JSON structure. Returns list of errors (empty = valid)."""
    errors: list[str] = []

    if data.get("type") != "excalidraw":
        errors.append(f"Expected type 'excalidraw', got '{data.get('type')}'")

    if "elements" not in data:
        errors.append("Missing 'elements' array")
    elif not isinstance(data["elements"], list):
        errors.append("'elements' must be an array")
    elif len(data["elements"]) == 0:
        errors.append("'elements' array is empty — nothing to render")
    else:
        # Check for text overflows
        for el in data["elements"]:
            if el.get("type") == "text" and not el.get("isDeleted"):
                text = el.get("text", "")
                font_family = el.get("fontFamily", 1)
                font_size = el.get("fontSize", 20)
                width = el.get("width", 0)
                height = el.get("height", 0)
                el_id = el.get("id", "unknown")

                bounds = calculate_excalidraw_bounds(
                    text, font_family, font_size, 
                    current_width=width, current_height=height
                )
                
                if bounds.get("overflowDetected"):
                    errors.append(f"Element '{el_id}': {bounds['error']}")

        # Check for component collisions (overstacking)
        collision_errors = detect_collisions(data["elements"], min_gap=30.0)
        errors.extend(collision_errors)

    return errors


def compute_bounding_box(elements: list[dict]) -> tuple[float, float, float, float]:
    """Compute bounding box (min_x, min_y, max_x, max_y) across all elements."""
    min_x = float("inf")
    min_y = float("inf")
    max_x = float("-inf")
    max_y = float("-inf")

    for el in elements:
        if el.get("isDeleted"):
            continue
        x = el.get("x", 0)
        y = el.get("y", 0)
        w = el.get("width", 0)
        h = el.get("height", 0)

        # For arrows/lines, points array defines the shape relative to x,y
        if el.get("type") in ("arrow", "line") and "points" in el:
            for px, py in el["points"]:
                min_x = min(min_x, x + px)
                min_y = min(min_y, y + py)
                max_x = max(max_x, x + px)
                max_y = max(max_y, y + py)
        else:
            min_x = min(min_x, x)
            min_y = min(min_y, y)
            max_x = max(max_x, x + abs(w))
            max_y = max(max_y, y + abs(h))

    if min_x == float("inf"):
        return (0, 0, 800, 600)

    return (min_x, min_y, max_x, max_y)


def render(input_path: str, output_path: str | None = None, scale: int = 2, width: int = 1920) -> Path:
    """Render Excalidraw JSON to PNG."""
    input_p = Path(input_path)
    output_p = Path(output_path) if output_path else input_p.with_suffix(".png")

    with open(input_p, "r") as f:
        raw = f.read()
        try:
            data = json.loads(raw)
        except json.JSONDecodeError as e:
            print(f"ERROR: Failed to parse JSON in {input_path}: {e}", file=sys.stderr)
            sys.exit(1)

    errors = validate_excalidraw(data)
    if errors:
        print(f"ERROR: Invalid Excalidraw file:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        sys.exit(1)

    # Compute viewport size from element bounding box
    elements = [e for e in data["elements"] if not e.get("isDeleted")]
    min_x, min_y, max_x, max_y = compute_bounding_box(elements)
    padding = 80
    view_width = max_x - min_x + (padding * 2)
    view_height = max_y - min_y + (padding * 2)

    # Rendering template
    template_path = Path(__file__).parent / "render_template.html"
    with open(template_path, "r") as f:
        html = f.read()

    html = html.replace("{{EXCALIDRAW_JSON}}", json.dumps(data))
    html = html.replace("{{WIDTH}}", str(view_width))
    html = html.replace("{{HEIGHT}}", str(view_height))

    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": int(view_width * scale), "height": int(view_height * scale)})
        page.set_content(html)
        
        # Wait for Excalidraw to finish rendering
        page.wait_for_selector(".excalidraw-container", state="attached")
        
        # Take a screenshot of the viewport
        page.screenshot(path=str(output_p), full_page=True, scale="device")
        browser.close()

    return output_p


def main():
    parser = argparse.ArgumentParser(description="Render Excalidraw JSON to PNG.")
    parser.get_default("input")
    parser.add_argument("input", help="Path to .excalidraw file")
    parser.add_argument("--output", help="Output PNG path (default: input.png)")
    parser.add_argument("--scale", type=int, default=2, help="Scale factor (default: 2)")
    parser.add_argument("--width", type=int, default=1920, help="Viewport width (default: 1920)")

    args = parser.parse_args()

    if not Path(args.input).exists():
        print(f"ERROR: File not found: {args.input}", file=sys.stderr)
        sys.exit(1)

    png_path = render(args.input, args.output, args.scale, args.width)
    print(str(png_path))


if __name__ == "__main__":
    main()
