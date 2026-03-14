---
name: excalidraw
description: Create Excalidraw diagram JSON files that make visual arguments. Use whenever the user wants to visualize, diagram, or map out anything — workflows, architectures, concepts, processes, comparisons, timelines, system designs, data flows, or mental models. If the user mentions drawing, charting, diagramming, or wants to "see how X works", use this skill even if they don't say "Excalidraw".
---

# Excalidraw Diagram Creator

Generate `.excalidraw` JSON files that **argue visually**, not just display information.

**Setup:** If the user asks you to set up this skill (renderer, dependencies, etc.), see `README.md` for instructions.

## Customization

**All colors and brand-specific styles live in one file:** `references/color-palette.md`. Read it before generating any diagram and use it as the single source of truth for all color choices — shape fills, strokes, text colors, evidence artifact backgrounds, everything.

To make this skill produce diagrams in your own brand style, edit `color-palette.md`. Everything else in this file is universal design methodology and Excalidraw best practices.

---

## Core Philosophy

**Diagrams should ARGUE, not DISPLAY.**

A diagram isn't formatted text. It's a visual argument that shows relationships, causality, and flow that words alone can't express. The shape should BE the meaning.

**The Isomorphism Test**: If you removed all text, would the structure alone communicate the concept? If not, redesign.

**The Education Test**: Could someone learn something concrete from this diagram, or does it just label boxes? A good diagram teaches—it shows actual formats, real event names, concrete examples.

---

## Depth Assessment (Do This First)

Before designing, determine what level of detail this diagram needs:

### Simple/Conceptual Diagrams
Use abstract shapes when:
- Explaining a mental model or philosophy
- The audience doesn't need technical specifics
- The concept IS the abstraction (e.g., "separation of concerns")

### Comprehensive/Technical Diagrams
Use concrete examples when:
- Diagramming a real system, protocol, or architecture
- The diagram will be used to teach or explain (e.g., YouTube video)
- The audience needs to understand what things actually look like
- You're showing how multiple technologies integrate

**For technical diagrams, you MUST include evidence artifacts** (see below).

---

## Research Mandate (For Technical Diagrams)

**Before drawing anything technical, research the actual specifications.**

If you're diagramming a protocol, API, or framework:
1. Look up the actual JSON/data formats
2. Find the real event names, method names, or API endpoints
3. Understand how the pieces actually connect
4. Use real terminology, not generic placeholders

Bad: "Protocol" → "Frontend"
Good: "AG-UI streams events (RUN_STARTED, STATE_DELTA, A2UI_UPDATE)" → "CopilotKit renders via createA2UIMessageRenderer()"

**Research makes diagrams accurate AND educational.**

---

## Evidence Artifacts

Evidence artifacts are concrete examples that prove your diagram is accurate and help viewers learn. Include them in technical diagrams.

**Types of evidence artifacts** (choose what's relevant to your diagram):

| Artifact Type | When to Use | How to Render |
|---------------|-------------|---------------|
| **Code snippets** | APIs, integrations, implementation details | Dark rectangle + syntax-colored text (see color palette for evidence artifact colors) |
| **Data/JSON examples** | Data formats, schemas, payloads | Dark rectangle + colored text (see color palette) |
| **Event/step sequences** | Protocols, workflows, lifecycles | Timeline pattern (line + dots + labels) |
| **UI mockups** | Showing actual output/results | Nested rectangles mimicking real UI |
| **Real input content** | Showing what goes IN to a system | Rectangle with sample content visible |
| **API/method names** | Real function calls, endpoints | Use actual names from docs, not placeholders |

**Example**: For a diagram about a streaming protocol, you might show:
- The actual event names from the spec (not just "Event 1", "Event 2")
- A code snippet showing how to connect
- What the streamed data actually looks like

**Example**: For a diagram about a data transformation pipeline:
- Show sample input data (actual format, not "Input")
- Show sample output data (actual format, not "Output")
- Show intermediate states if relevant

The key principle: **show what things actually look like**, not just what they're called.

---

## Multi-Zoom Architecture

Comprehensive diagrams operate at multiple zoom levels simultaneously. Think of it like a map that shows both the country borders AND the street names.

### Level 1: Summary Flow
A simplified overview showing the full pipeline or process at a glance. Often placed at the top or bottom of the diagram.

*Example*: `Input → Processing → Output` or `Client → Server → Database`

### Level 2: Section Boundaries
Labeled regions that group related components. These create visual "rooms" that help viewers understand what belongs together.

*Example*: Grouping by responsibility (Backend / Frontend), by phase (Setup / Execution / Cleanup), or by team (User / System / External)

### Level 3: Detail Inside Sections
Evidence artifacts, code snippets, and concrete examples within each section. This is where the educational value lives.

*Example*: Inside a "Backend" section, you might show the actual API response format, not just a box labeled "API Response"

**For comprehensive diagrams, aim to include all three levels.** The summary gives context, the sections organize, and the details teach.

### Bad vs Good

| Bad (Displaying) | Good (Arguing) |
|------------------|----------------|
| 5 equal boxes with labels | Each concept has a shape that mirrors its behavior |
| Card grid layout | Visual structure matches conceptual structure |
| Icons decorating text | Shapes that ARE the meaning |
| Same container for everything | Distinct visual vocabulary per concept |
| Everything in a box | Free-floating text with selective containers |

### Simple vs Comprehensive (Know Which You Need)

| Simple Diagram | Comprehensive Diagram |
|----------------|----------------------|
| Generic labels: "Input" → "Process" → "Output" | Specific: shows what the input/output actually looks like |
| Named boxes: "API", "Database", "Client" | Named boxes + examples of actual requests/responses |
| "Events" or "Messages" label | Timeline with real event/message names from the spec |
| "UI" or "Dashboard" rectangle | Mockup showing actual UI elements and content |
| ~30 seconds to explain | ~2-3 minutes of teaching content |
| Viewer learns the structure | Viewer learns the structure AND the details |

**Simple diagrams** are fine for abstract concepts, quick overviews, or when the audience already knows the details. **Comprehensive diagrams** are needed for technical architectures, tutorials, educational content, or when you want the diagram itself to teach.

---

## Container vs. Free-Floating Text

**Not every piece of text needs a shape around it.** Default to free-floating text. Add containers only when they serve a purpose.

| Use a Container When... | Use Free-Floating Text When... |
|------------------------|-------------------------------|
| It's the focal point of a section | It's a label or description |
| It needs visual grouping with other elements | It's supporting detail or metadata |
| Arrows need to connect to it | It describes something nearby |
| The shape itself carries meaning (decision diamond, etc.) | Typography alone creates sufficient hierarchy |
| It represents a distinct "thing" in the system | It's a section title, subtitle, or annotation |

**Typography as hierarchy**: Use font size, weight, and color to create visual hierarchy without boxes. A 28px title doesn't need a rectangle around it.

**The container test**: For each boxed element, ask "Would this work as free-floating text?" If yes, remove the container.

---

## Design Process (Do This BEFORE Generating JSON)

### Step 0: Assess Depth Required
Before anything else, determine if this needs to be:
- **Simple/Conceptual**: Abstract shapes, labels, relationships (mental models, philosophies)
- **Comprehensive/Technical**: Concrete examples, code snippets, real data (systems, architectures, tutorials)

**If comprehensive**: Do research first. Look up actual specs, formats, event names, APIs.

### Step 1: Understand Deeply
Read the content. For each concept, ask:
- What does this concept **DO**? (not what IS it)
- What relationships exist between concepts?
- What's the core transformation or flow?
- **What would someone need to SEE to understand this?** (not just read about)

### Step 2: Map Concepts to Patterns
For each concept, find the visual pattern that mirrors its behavior:

| If the concept... | Use this pattern |
|-------------------|------------------|
| Spawns multiple outputs | **Fan-out** (radial arrows from center) |
| Combines inputs into one | **Convergence** (funnel, arrows merging) |
| Has hierarchy/nesting | **Tree** (lines + free-floating text) |
| Is a sequence of steps | **Timeline** (line + dots + free-floating labels) |
| Loops or improves continuously | **Spiral/Cycle** (arrow returning to start) |
| Is an abstract state or context | **Cloud** (overlapping ellipses) |
| Transforms input to output | **Assembly line** (before → process → after) |
| Compares two things | **Side-by-side** (parallel with contrast) |
| Separates into phases | **Gap/Break** (visual separation between sections) |

### Step 3: Ensure Variety
For multi-concept diagrams: **each major concept must use a different visual pattern**. No uniform cards or grids.

### Step 4: Sketch the Flow
Before JSON, mentally trace how the eye moves through the diagram. There should be a clear visual story.

### Step 5: Generate JSON
Only now create the Excalidraw elements. **See below for how to handle large diagrams.**

### Step 6: Render & Validate (MANDATORY)
After generating the JSON, you MUST run the render-view-fix loop until the diagram looks right. This is not optional — see the **Render & Validate** section below for the full process.

---

## Large / Comprehensive Diagram Strategy

**For comprehensive or technical diagrams, you MUST build the JSON one section at a time.** Do NOT attempt to generate the entire file in a single pass. This is a hard constraint — Claude Code has a ~32,000 token output limit per response, and a comprehensive diagram easily exceeds that in one shot. Even if it didn't, generating everything at once leads to worse quality. Section-by-section is better in every way.

### The Section-by-Section Workflow

**Phase 1: Build each section**

1. **Create the base file** with the JSON wrapper (`type`, `version`, `appState`, `files`) and the first section of elements.
2. **Add one section per edit.** Each section gets its own dedicated pass — take your time with it. Think carefully about the layout, spacing, and how this section connects to what's already there.
3. **Use descriptive string IDs** (e.g., `"trigger_rect"`, `"arrow_fan_left"`) so cross-section references are readable.
4. **Namespace seeds by section** (e.g., section 1 uses 100xxx, section 2 uses 200xxx) to avoid collisions.
5. **Update cross-section bindings** as you go. When a new section's element needs to bind to an element from a previous section (e.g., an arrow connecting sections), edit the earlier element's `boundElements` array at the same time.

**Phase 2: Review the whole**

After all sections are in place, read through the complete JSON and check:
- Are cross-section arrows bound correctly on both ends?
- Is the overall spacing balanced, or are some sections cramped while others have too much whitespace?
- Do IDs and bindings all reference elements that actually exist?

Fix any alignment or binding issues before rendering.

**Phase 3: Render & validate**

Now run the render-view-fix loop from the Render & Validate section. This is where you'll catch visual issues that aren't obvious from JSON — overlaps, clipping, imbalanced composition.

### Section Boundaries

Plan your sections around natural visual groupings from the diagram plan. A typical large diagram might split into:

- **Section 1**: Entry point / trigger
- **Section 2**: First decision or routing
- **Section 3**: Main content (hero section — may be the largest single section)
- **Section 4-N**: Remaining phases, outputs, etc.

Each section should be independently understandable: its elements, internal arrows, and any cross-references to adjacent sections.

### What NOT to Do

- **Don't generate the entire diagram in one response.** You will hit the output token limit and produce truncated, broken JSON. Even if the diagram is small enough to fit, splitting into sections produces better results.
- **Don't use a coding agent** to generate the JSON. The agent won't have sufficient context about the skill's rules, and the coordination overhead negates any benefit.
- **Don't write a Python generator script.** The templating and coordinate math seem helpful but introduce a layer of indirection that makes debugging harder. Hand-crafted JSON with descriptive IDs is more maintainable.

---

## Visual Pattern Library

### Fan-Out (One-to-Many)
Central element with arrows radiating to multiple targets. Use for: sources, PRDs, root causes, central hubs.
```
        ○
       ↗
  □ → ○
       ↘
        ○
```

### Convergence (Many-to-One)
Multiple inputs merging through arrows to single output. Use for: aggregation, funnels, synthesis.
```
  ○ ↘
  ○ → □
  ○ ↗
```

### Tree (Hierarchy)
Parent-child branching with connecting lines and free-floating text (no boxes needed). Use for: file systems, org charts, taxonomies.
```
  label
  ├── label
  │   ├── label
  │   └── label
  └── label
```
Use `line` elements for the trunk and branches, free-floating text for labels.

### Spiral/Cycle (Continuous Loop)
Elements in sequence with arrow returning to start. Use for: feedback loops, iterative processes, evolution.
```
  □ → □
  ↑     ↓
  □ ← □
```

### Cloud (Abstract State)
Overlapping ellipses with varied sizes. Use for: context, memory, conversations, mental states.

### Assembly Line (Transformation)
Input → Process Box → Output with clear before/after. Use for: transformations, processing, conversion.
```
  ○○○ → [PROCESS] → □□□
  chaos              order
```

### Side-by-Side (Comparison)
Two parallel structures with visual contrast. Use for: before/after, options, trade-offs.

For **two-column comparison diagrams** (e.g. two approaches, before/after), always use the strict coordinate grid and symmetry rules in **Pattern F (Parallel Pipeline Comparison)** in the AI Research Paper Diagram Patterns section. Key rules: `left_column_width === right_column_width`, paired rows share identical Y-coordinates, no cross-column arrows.

For **multi-paper research comparisons** (2+ arxiv papers), use **Pattern J (Multi-Paper Synthesis Diagram)** instead — it scales to any N with a formulaic column width and produces a synthesis diagram focused on shared foundations, key differences, and performance landscape.

### Gap/Break (Separation)
Visual whitespace or barrier between sections. Use for: phase changes, context resets, boundaries.

### Lines as Structure
Use lines (type: `line`, not arrows) as primary structural elements instead of boxes:
- **Timelines**: Vertical or horizontal line with small dots (10-20px ellipses) at intervals, free-floating labels beside each dot
- **Tree structures**: Vertical trunk line + horizontal branch lines, with free-floating text labels (no boxes needed)
- **Dividers**: Thin dashed lines to separate sections
- **Flow spines**: A central line that elements relate to, rather than connecting boxes

```
Timeline:           Tree:
  ●─── Label 1        │
  │                   ├── item
  ●─── Label 2        │   ├── sub
  │                   │   └── sub
  ●─── Label 3        └── item
```

Lines + free-floating text often creates a cleaner result than boxes + contained text.

---

### AI Research Paper Diagram Patterns

These patterns appear in every ML/AI paper diagram and encode domain knowledge the general Visual Pattern Library does not cover. Use them whenever generating diagrams from research papers.

#### ML Semantic Color Vocabulary

Colors encode *what role a component plays in the ML pipeline*. These map onto the existing color-palette.md entries — the ML names are aliases, not new colors.

| ML Role | Fill | Stroke | Palette alias |
|---------|------|--------|--------------|
| Input / Sensor | `#fed7aa` | `#c2410c` | Start/Trigger |
| Encoding / Compression | `#93c5fd` | `#1e3a5f` | Tertiary |
| Latent / Representation | `#ddd6fe` | `#6d28d9` | AI/LLM |
| Planning / Inference | `#fef3c7` | `#b45309` | Decision |
| Output / Action | `#a7f3d0` | `#047857` | End/Success |
| Borrowed component | `#dbeafe` | `#1e40af` | Inactive/Disabled |
| Training / Backstage | `#1e293b` (dark) | `#1e3a5f` | Evidence artifact background |

A reader who learns this mapping from one paper diagram can orient in any subsequent one instantly.

**Text color on dark backstage boxes**: `#22c55e` (green) for data/equations, `#60a5fa` (blue) for section titles, `#ffffff` for short headings.

---

#### Pattern A — Evidence Branching Layout

The default structural pattern for any ML paper with 3+ pipeline steps.

```
  [Step 1] ──→ [Step 2] ──→ [Step 3] ──→ [Step 4]
                  ↓               ↓
              ┌────────┐     ┌────────┐
              │ dark   │     │ dark   │
              │ detail │     │ detail │
              └────────┘     └────────┘
```

- **Top layer**: pipeline spine — colored step rectangles connected by horizontal arrows, all at the same Y
- **Bottom layer**: dark artifact boxes branching downward from 2–3 key steps only (not every step)

**Specific values:**
- Pipeline steps: `width: 180–220`, `height: 70–80`, `roughness: 0`, `roundness: {type: 3}`
- Gap between steps: 50–60px
- Connecting arrows: `strokeColor: "#64748b"`, `strokeWidth: 2`, horizontal only
- Branch arrows: `strokeWidth: 1`, `strokeStyle: "dashed"`, stroke color matches parent step's stroke, straight down
- Branch gap (bottom of step to top of artifact): 40–45px
- Artifact boxes: `backgroundColor: "#1e293b"`, `strokeWidth: 1`, `width: 260–300`, `height: 120–160`
- Artifact text: `fontSize: 12`, `fontFamily: 3`, `strokeColor: "#22c55e"`, `textAlign: "left"`, `lineHeight: 1.4`

**Rule**: Only branch to an artifact when the detail changes the reader's understanding of that step.

---

#### Pattern B — Eyebrow Labels

Short ALL-CAPS label floating inside the top-left of a section box, 8–10px above the main text. Enables quick scanning without extra nesting.

Examples: `"CORE INSIGHT"`, `"METHOD PIPELINE"`, `"TRAINING"`, `"RESULTS"`, `"SHARED FOUNDATION"`, `"KEY DIFFERENCE"`

> **Important for AI research paper diagrams:** The following eyebrow labels must use their exact strings — all uppercase, two words, no hyphens:
> - Hero box: **`CORE INSIGHT`** (not "Core Insight" or "CORE-INSIGHT")
> - Key Choices box: **`KEY CHOICES`** (not "Key Choices" or "Key-Choices")
> - Shared Foundation section: **`SHARED FOUNDATION`**
> - Axes of Variation section: **`AXES OF VARIATION`**
> - Performance Landscape section: **`PERFORMANCE LANDSCAPE`**
>
> Verification checks for these exact strings.

**Values:**
- `fontSize: 11–12`, `fontFamily: 3`, `textAlign: "left"`
- `strokeColor`: match the parent box's stroke color
- Position: `x = box_x + 12`, `y = box_y + 7` — free-floating, not contained
- Main body text starts ~20px below the eyebrow

**Do not use** on individual pipeline step nodes — only on large section containers.

---

#### Pattern C — Novelty Markers (★)

Marks the paper's own contributions vs. borrowed components at a glance.

**Pipeline step labels:**
- Novel: `"★ Latent Frame Injection"` — full semantic color fill, `strokeWidth: 2`
- Borrowed: `"VAE Encoding"` — muted `#dbeafe` fill (Inactive/Disabled), `strokeWidth: 1`

**Artifact box content:**
- `"★ NOVEL: actions encoded as latent frames — no new modules"` on the specific line describing the contribution

**Rule**: Do not mark more than 2–3 steps as novel per diagram. If everything is starred, nothing stands out.

---

#### Pattern D — Result Badge Row

Horizontal row of result badges (minimum 2, typically 3–4) at the bottom of the diagram. Replaces tables — scannable and celebratory.

```
┌────────────────────────┐
│   LIBERO Simulation    │   ← fontSize 13, strokeColor "#064e3b"
│      98.5% success     │   ← fontSize 24, strokeColor "#047857"  ← visual anchor
│   +3.5pp vs. prior     │   ← fontSize 13, strokeColor "#064e3b"
└────────────────────────┘
```

**Values:**
- Rectangle: `backgroundColor: "#a7f3d0"`, `strokeColor: "#047857"`, `strokeWidth: 2`, `height: 110–120`, `width: 380–480`, `roundness: {type: 3}`. **(Single-paper diagrams only. For Pattern J synthesis diagrams, badge height is 44px per column — see Assembly Order step 6.)**
- Gap between badges: 20px
- All three text lines are free-floating, horizontally centered within the badge width
- Section eyebrow `"RESULTS"` floats 8px above the leftmost badge

**For efficiency/generalization wins** (not a numeric SOTA score): use yellow (`#fef3c7` / `#b45309`) instead of teal.

**In comparison mode (Mode B) — mark the winning paper per metric:**
- Winner's badge: `strokeWidth: 3` (vs. baseline `2`) + append `"★ WINS"` on the delta line
- Loser's badge: `strokeWidth: 1`, lighter stroke `strokeColor: "#6ee7b7"` (muted teal) — still present, just visually recedes
- This makes the winner scannable at a glance without changing badge layout or color scheme
- **Note for Pattern J synthesis diagrams:** Winner/loser badge styling (above) applies only to the result badges in section ② (per-paper cards). Section ④ (Performance Landscape) uses free-floating text ranking with `strokeColor` differences only — `"#6ee7b7"` for winners, `"#94a3b8"` for others. Do NOT add badge containers to section ④.

---

#### Pattern E — Dark Box Hierarchy

| Variant | Background | Stroke | Use For |
|---------|-----------|--------|---------|
| Training details | `#1e293b` | `#1e3a5f` (neutral) | Loss, datasets, hyperparameters |
| Evidence artifact | `#1e293b` | Colored (matches parent step's stroke) | Component detail branching off a pipeline step |
| Limitation | `#1e293b` | `#ef4444` (red) | Failure modes, scope restrictions |

**Rule**: Dark = secondary/reference. The primary pipeline must be fully readable without any dark box.

---

#### Pattern F — Parallel Pipeline Comparison

Extends the Side-by-Side grid (see above) for two-paper comparison with pipeline-specific rules.

**Internal column structure (top → bottom):**
1. Column header: full 1200px wide, `height: 60`
2. Core Insight box: full 1200px, `height: 120–140`, purple `#ddd6fe`
3. Pipeline row: N steps × equal width within 1200px — if 5 steps: `(1200 - 4×20) / 5 = 224px` each
4. Artifact branch row: dark boxes below the 2–3 most important steps per column
5. Training box: full 1200px, dark `#1e293b`
6. Results badges: 3–4 within 1200px

**Non-negotiable alignment rules:**
- Every paired row (step N col A vs step N col B) must share identical Y-coordinates — verify by reading actual `y` values in the JSON
- Artifact rows in both columns must start at the same Y
- **NO cross-column arrows** — layout separation communicates architectural independence

**Contrast row at bottom:**
- Full-width `width = 2540`, dark `#1e293b`, eyebrow `"KEY DIFFERENCE"`
- Free-floating text with dashed vertical dividers (`strokeStyle: "dashed"`, `strokeColor: "#94a3b8"`) separating sub-areas
- Do not use a table — structured prose scales better for nuanced comparisons

---

#### Pattern G — Math Notation in Artifacts

Always inside dark evidence boxes, never in pipeline step labels.

**Unicode substitutions:**

| Math | Unicode |
|------|---------|
| θ (theta) | `θ` |
| σ (sigma) | `σ` |
| ε (epsilon) | `ε` |
| λ (lambda) | `λ` |
| L2 norm | `\|\|·\|\|²` |
| gradient | `∇` |
| approximately | `≈` |
| arrow | `→` |

- Good: `Loss: ||D_θ(x₀+n; σ) - x₀||²`
- Good: `Objective: L_diff + λ·L_action`
- Bad: `some diffusion loss` (too vague to teach)
- Bad: LaTeX syntax — won't render as readable text

Keep to one line. If multi-term, split at `+` boundaries and label each sub-loss.

---

#### Pattern H — Nonlinear Pipeline Topologies

Pattern A covers linear sequential pipelines. When the paper's architecture is nonlinear, use one of these three sub-patterns.

**H1 — Parallel Branches (Fan-out → Merge)**
When one step produces two parallel paths that later reconverge:

```
[Step 1] ──→ [Step 2A] ──────────────→ [Step 3: Merge]
               ↘ [Step 2B] ──↗
```

- Place Step 2A and Step 2B at the **same Y coordinate** — visual parallelism = conceptual parallelism
- Place the merge node one row below (Y += step_height + row_gap)
- Arrows from Step 1 to Step 2A and Step 2B: diagonal, `strokeStyle: "solid"`, `strokeWidth: 2`
- Arrows from Step 2A and Step 2B to merge node: diagonal, converging, same stroke color
- Both branches use ML semantic colors appropriate to their role (may differ)
- Artifact boxes may branch below either or both parallel steps independently

**H2 — Encoder-Decoder Architecture**
When data flows through a compression bottleneck and back up:

```
[Input] → [Encoder 1] → [Encoder 2] → [Latent z] → [Decoder 1] → [Decoder 2] → [Output]
                                            ↑
                                    [Condition / Prompt]
```

- Encoder steps: Encoding/Compression color (`#93c5fd`)
- Latent bottleneck: Latent/Representation color (`#ddd6fe`), **larger size** (`height: 90–100` vs. `70–80`) and `strokeWidth: 3` to visually emphasize the pivot point
- Decoder steps: Planning/Inference (`#fef3c7`) or Output/Action (`#a7f3d0`) depending on role
- Conditional input: branch arrow entering the decoder from below or above, labeled with conditioning type (e.g., "text prompt", "class token")
- Eyebrow label `"ENCODER"` floats above first encoder step; `"DECODER"` floats above first decoder step

**H3 — Feedback Loop / Iterative Refinement**
When the model runs for T steps or denoises progressively:

```
        ┌──────────────────────┐
        ↓                      │
[Noisy z_T] → [Model θ] → [Refined z_{t-1}]  ──→  [Final Output z_0]
```

- Show the model as a single purple box (Latent/Representation) — it is the same model run repeatedly
- Use a **curved return arrow** from output back to model input, labeled `"×T steps"` or `"denoising loop"`
- Return arrow: `strokeStyle: "dashed"`, `strokeColor: "#6d28d9"`, `endArrowhead: "arrow"`, routed above or below the pipeline
- Starting state (left): noisy/unrefined input — gray or muted fill (`#e2e8f0` / `#94a3b8`)
- Final output (right): clean/refined result — teal (Output/Action color `#a7f3d0`)
- Artifact box off the model node: denoising schedule, noise level σ_t, guidance scale, step count
- Do NOT show all T iterations — show one representative pass + the return loop arrow

---

#### Pattern I — Ablation Results

For papers that report component ablation experiments. Do not use result badges — use a dark compact-table box.

```
┌──────────────────────────────────────────┐
│ ABLATION: Component Contribution         │  ← blue label #60a5fa
│ Full model:        95.3%                 │  ← white #ffffff
│ − w/o Component A:  89.1%  (−6.2pp)      │  ← yellow #fcd34d
│ − w/o Component B:  92.0%  (−3.3pp)      │  ← yellow #fcd34d
│ − w/o both:         81.5%  (−13.8pp)     │  ← red #fca5a5 (>5pp drop)
└──────────────────────────────────────────┘
```

**Specific values:**
- Rectangle: `backgroundColor: "#1e293b"`, `strokeColor: "#6d28d9"`, `strokeWidth: 2`, `height: 130–170`, `width: 460–600`, `roundness: {type: 3}`
- Section label "ABLATION:": `fontSize: 12`, `strokeColor: "#60a5fa"`
- Full model row: `fontSize: 13`, `strokeColor: "#ffffff"`
- Component-removed rows: `fontSize: 13`, `strokeColor: "#fcd34d"` (degradation signal)
- Delta color: `#fca5a5` (light red) if drop >5pp; `#fcd34d` (yellow) if ≤5pp
- Position: below result badges, right side of canvas — signals "supporting evidence, not main narrative"
- Eyebrow `"ABLATION"` in `strokeColor: "#6d28d9"` floats above the box

**When to use:** Only when the paper has a dedicated ablation section. For brief "without X" comparisons, note them in the result badge delta line instead.

---

#### Single-Paper Diagram Assembly Order

Build section-by-section to get cross-section bindings right:

1. Title text — free-floating, `fontSize: 16`, `strokeColor: "#64748b"`. **`y_title = 10`** (10px top margin).
2. **Core Insight hero box** — `backgroundColor: "#ddd6fe"`, `strokeColor: "#6d28d9"`, `strokeWidth: 3`, eyebrow `"CORE INSIGHT"` (fontSize 12, strokeColor `"#6d28d9"`, at `x=box_x+12`, `y=box_y+7`). **`hero_y = 30`** (below title). Size: `width: 1800` for single-paper diagrams (fixed canvas width); per-column width (1200px) for comparison diagrams (see Pattern F). **`hero_height = 100`** — use 100px as the default (upper bound of the 80–100 range); adjust down to 80px only if content is sparse. Content: one sentence completing "This paper proposes [core idea] by [method]" — concise, not verbose.
3. **Context box** (orange `#fed7aa`): position at `x = 60`, `y = hero_y + hero_height + 30`. **`h_context = 130`** — use 130px as the default (upper bound of the 100–130 range); adjust down to 100px only if content is sparse. `width: 500`, `strokeColor: "#c2410c"`, `strokeWidth: 1`, `roundness: {type: 3}`. Eyebrow: `"TASK & CONTEXT"`. Content (3 lines): domain label (bold), input→output format (e.g., `"Input: RGB + language → Output: joint actions"`), prior gap (1 sentence). Pipeline section label: free-floating `"METHOD PIPELINE"` in `strokeColor: "#1e40af"`, `fontSize: 14`, above or left of the first pipeline step.
4. Pipeline spine — N steps (typically 3–6) at same Y, colored by ML semantic role, horizontal arrows. **`y_pipeline = hero_y + hero_height + 30 + h_context + 40`** (below Context box: hero bottom + 30px gap + context box height `h_context` + 40px gap). Step width: `step_w = 190`, step height: `80`, gap between steps: `50`. First step at `x = 60`. Connecting arrows: horizontal, `strokeWidth: 2`, strokeColor matches source step.
5. Artifact branches — dark boxes (`backgroundColor: "#1e293b"`) from 2–3 key pipeline steps, dashed colored branch arrows. **`y_artifacts = y_pipeline + 80 + 40`** (40px below pipeline step bottoms). Box width: `280`, box height: `140`. Branch arrows: `strokeStyle: "dashed"`, `strokeWidth: 1`, strokeColor matches source pipeline step stroke, originate from bottom-center of the selected pipeline step.
6. Training dark box — **`y_training = y_artifacts + 140 + 40`** (40px below artifact box bottoms, where 140 = artifact box height from step 5). `width: 1800` (full canvas width), dark `#1e293b`, `height: 130`, eyebrow `"TRAINING"`. Content: 2–4 lines (loss function, dataset, training tricks, ablation highlights if present).
7. Result badge row — eyebrow `"RESULTS"` floats 8px above first badge, 3–4 teal badges. **`y_results = y_training + 130 + 30`** (30px below Training box bottom, where `y_training` is step 6's Y-position). Badge width: `floor((1800 - (count-1)×20) / count)`. Badge height: `110`. Badges start at `x = 60`.
8. Limitation annotation — dark `#1e293b`, red stroke `#ef4444`, `width: 1800`, `height: 90`. **`y_limitation = y_results + 110 + 30`** (30px below badge row bottom). **Total canvas height:** `y_limitation + 90 + 20` (20px bottom margin).

---

#### Pattern J — Multi-Paper Synthesis Diagram

The comparison diagram produced in Mode B Phase 3. Shows what N papers share and how they
differ — without reproducing individual pipelines (the individual `.excalidraw` files cover that).

**Canvas width:** Fixed at 2600px for all N.

**Column width formula:**
```
col_width = floor((2600 - 120 - (N-1) × 40) / N)
```
- 120 = left padding (60) + right padding (60)
- 40 = gap between each pair of adjacent columns
- **N = N_successful** (count of successfully processed papers — excludes 404-skipped papers)

Example values:

| N | col_width |
|---|-----------|
| 2 | 1220px |
| 3 | 800px |
| 4 | 590px |
| 5 | 464px |

**Column x-positions:**
```
x_i = 60 + (i-1) × (col_width + 40)    [i = 1 .. N_successful]
```

---

**Phase 2 item → diagram section mapping:**

| Phase 2 item | Where it goes in Pattern J |
|---|---|
| 1. Per-paper sentences | Core Insight box (1 sentence, may wrap to 2 lines, section ②) |
| 2. Shared foundation | Section ① content lines 1–2 |
| 3. Axes of variation | Section ③ content rows |
| 4. Performance ranking | Section ④ content rows |
| 5. Fair-comparison caveats | Section ① content line 3 |
| 6. Key Choices per paper | Key Choices box bullets per column (section ②) |

---

**Layout — 4 sections, top to bottom:**

**① Shared Foundation** (full width = 2540px, x=60):
- Rectangle: `backgroundColor: "#1e293b"`, `strokeColor: "#60a5fa"`, `strokeWidth: 2`, `roundness: {type: 3}`, `height: 100–120`
- Eyebrow: `"SHARED FOUNDATION"` — `fontSize: 12`, `strokeColor: "#60a5fa"`, at `x=72`, `y = box_y+7`
- Content (3 items, `fontSize: 13`, `strokeColor: "#e2e8f0"`):
  1. Shared problem / domain
  2. Common architectural building blocks (e.g., "All use transformer backbones pretrained on web data")
  3. Shared benchmarks / evaluation setup, including fair-comparison caveats

**② Per-Paper Cards** (N_successful columns of col_width each, starting 20px below ①):

For each paper i at `x = x_i`, width = `col_width`:

- **Column header** (free-floating, not a box): paper short-title — `fontSize: 14`, `strokeColor: "#1e40af"`, bold
- **Core Insight box**: `backgroundColor: "#ddd6fe"`, `strokeColor: "#6d28d9"`, `strokeWidth: 2`, `height: 80–100`, eyebrow `"CORE INSIGHT"`, 1–2 line summary. All Core Insight boxes in all columns must share identical Y-coordinates **and identical height** (set all to the height required by the longest text across all N_successful papers — do not let per-paper text variance cause height differences).
- **Key Choices box**: `backgroundColor: "#f1f5f9"`, `strokeColor: "#64748b"`, `strokeWidth: 1`, `height: 100–120`, eyebrow `"KEY CHOICES"`, 2–3 bullet noun-phrases (no full sentences). All Key Choices boxes must share identical Y-coordinates **and identical height** (set all to the height required by the most bullets across all N_successful papers).
- **Result badges** (Pattern D): 2–3 badges within `col_width`. Each badge width = `floor((col_width - (count-1)×10) / count)`. Apply winner-marking (`strokeWidth: 3` + `"★ WINS"`) per Pattern D comparison rules. All badge rows must share identical Y-coordinates.

**Inter-row spacing within each paper card:** Place Key Choices 15px below Core Insight: `y_key_choices = y_core_insight + h_core_insight + 15`. Place badge rows 15px below Key Choices: `y_badges = y_key_choices + h_key_choices + 15`. Use the same `h_core_insight` and `h_key_choices` values across all columns (the uniform heights set in the Core Insight and Key Choices box specs above).
- **Column dividers**: thin dashed vertical lines between columns — `strokeStyle: "dashed"`, `strokeColor: "#94a3b8"`, spanning the full height of section ②.

**Do NOT** place pipeline step details in paper cards. The individual `.excalidraw` files contain that.

**③ Axes of Variation** (full width = 2540px, 20px below ②):
- Rectangle: `backgroundColor: "#1e293b"`, `strokeColor: "#f59e0b"`, `strokeWidth: 2`, `roundness: {type: 3}`
- Eyebrow: `"AXES OF VARIATION"` — `fontSize: 12`, `strokeColor: "#f59e0b"`
- Content (3–5 rows, one per dimension axis):
  - Format: `"[Axis]: [Paper 1 value] | [Paper 2 value] | [Paper 3 value]"`
  - `fontSize: 13`, `strokeColor: "#e2e8f0"` for dimension label; `strokeColor: "#94a3b8"` (muted) for values
  - Typical axes: Architecture, Training Objective, Data Requirements, Compute Cost, Generalization scope
- Height: `h_section_③ = (num_axes × 25) + 60` where `num_axes` = the count of axis rows; the 60px accounts for eyebrow + top/bottom padding.

**④ Performance Landscape** (full width = 2540px, 20px below ③):
- Rectangle: `backgroundColor: "#1e293b"`, `strokeColor: "#10b981"`, `strokeWidth: 2`, `roundness: {type: 3}`
- Eyebrow: `"PERFORMANCE LANDSCAPE"` — `fontSize: 12`, `strokeColor: "#10b981"`
- Content (one row per benchmark):
  - Format: `"[Benchmark]: [Winner ★] (score) > [2nd] (score) > [3rd] (score)"`
  - Winner text: `strokeColor: "#6ee7b7"` (teal). Others: `strokeColor: "#94a3b8"` (muted gray).
  - Include delta if available: append `"+3.5pp over next"` after winner's score.
  - If two papers tie for first: apply `★ WINS` to both and write `"TIED"` (or `"+0pp over next"`) instead of a delta. Do not assign a single winner arbitrarily.
  - Only list benchmarks where at least 2 papers report results.
- Height: `h_section_④ = (num_benchmarks × 25) + 60` where `num_benchmarks` = the number of benchmark rows from Phase 2 item 4 (use `num_benchmarks = 1` if the no-shared-benchmarks fallback is used); the 60px accounts for eyebrow + top/bottom padding.
- **If Phase 2 item 4 used the no-shared-benchmarks fallback:** use this single text row in `strokeColor: "#94a3b8"` (muted gray): `"Non-overlapping benchmarks — see individual diagrams for task-specific scores."` Do not omit section ④ — the box must still be drawn with its standard styling.

---

**Non-negotiable rules:**
- Section ①, ③, ④ always use `x=60`, `width=2540` — full canvas span
- Column positions follow the formula exactly — compute numerically, do not eyeball
- All Core Insight boxes across all columns share identical Y **and identical height**; same for Key Choices boxes (identical Y and identical height); badge rows share identical Y-coordinates only
- No pipeline detail in paper cards
- No cross-column arrows

---

#### Multi-Paper Synthesis Diagram Assembly Order

Build section-by-section, computing column positions from the formula before placing any element:

1. **Compute column geometry first** — set `N = N_successful` (the count of successfully processed papers passed to the skill — excludes 404-skipped papers). Calculate `col_width = floor((2600 - 120 - (N-1)×40) / N)` and each `x_i = 60 + (i-1) × (col_width + 40)`. Write these values down; use them for every element in steps 3–6.
2. **Section ① — Shared Foundation** (full width): `backgroundColor: "#1e293b"`, `strokeColor: "#60a5fa"`, eyebrow `"SHARED FOUNDATION"`. Place at `x=60, y=20, width=2540`. **`y_section_① = 20`** (20px top margin). **`h_section_① = 120`** — use 120px as the default (upper bound of the 100–120px range) to ensure 3 content lines plus the eyebrow fit comfortably; adjust down to 100px only if content is sparse.
3. **Column headers** — N_successful free-floating titles at each `x_i`. **`y_column_header = y_section_① + h_section_① + 20`** — 20px below the bottom of section ①. This value is the top of section ②; use it as the top anchor for column dividers in step 7. `fontSize: 14`, `strokeColor: "#1e40af"`.
4. **Core Insight boxes** — N_successful boxes, one at each `x_i`, identical Y-coordinate **and identical height** across all columns (set all to the height required by the longest Core Insight text). **`y_core_insight = y_column_header + 24`** — 24px below the column header's top edge (accounts for the column header's rendered height at fontSize 14: ~20px text height + 4px gap). All Core Insight boxes use this same `y` value. `backgroundColor: "#ddd6fe"`, `strokeColor: "#6d28d9"`, eyebrow `"CORE INSIGHT"`.
5. **Key Choices boxes** — N_successful boxes below Core Insight, identical Y-coordinate **and identical height** across all columns (set all to the height required by the most bullets across all N_successful papers). Place at `y_key_choices = y_core_insight + h_core_insight + 15`. `backgroundColor: "#f1f5f9"`, `strokeColor: "#64748b"`, eyebrow `"KEY CHOICES"`, 2–3 noun-phrase bullets each.
6. **Result badge rows** — N_successful sets of 2–3 badges below Key Choices, identical Y-coordinates across all columns. Place at `y_badges = y_key_choices + h_key_choices + 15`. Apply Pattern D winner-marking (`strokeWidth: 3` + `"★ WINS"`). Badge width: `floor((col_width - (count-1)×10) / count)`. **Badge height: 44px for every column** — use this uniform value as `h_badges` when computing `y_section_③` in step 8.
7. **Column dividers** — dashed vertical lines between columns spanning the full height of section ②.
8. **Section ③ — Axes of Variation** (full width): `backgroundColor: "#1e293b"`, `strokeColor: "#f59e0b"`, eyebrow `"AXES OF VARIATION"`. Place at `x=60, width=2540`. `y_section_③ = y_badges + h_badges + 20` — 20px below the bottom of the badge rows (the last element in section ②). **`h_section_③ = (num_axes × 25) + 60`** where `num_axes` = the number of axes rows from Phase 2 item 3 (typically 3–5); the 60px accounts for eyebrow + top/bottom padding. Use this value as `h_section_③` in step 9's `y_section_④` formula.
9. **Section ④ — Performance Landscape** (full width): `backgroundColor: "#1e293b"`, `strokeColor: "#10b981"`, eyebrow `"PERFORMANCE LANDSCAPE"`. Place at `x=60, width=2540`. `y_section_④ = y_section_③ + h_section_③ + 20`. **`h_section_④ = (num_benchmarks × 25) + 60`** where `num_benchmarks` = the count of benchmark rows from Phase 2 item 4 (use `1` if the no-shared-benchmarks fallback is used); the 60px accounts for eyebrow + top/bottom padding. **Total canvas height:** `y_section_④ + h_section_④ + 20` (20px bottom margin).

---

#### Targeted Correction Pass

Use when the paper-visual-explainer agent invokes you after a verification flag — not for
a fresh diagram, but to fix specific missing dimensions in an already-saved file.

**Invocation signature you will receive:**
- Existing diagram path (e.g., `Artefacts/1706.03762.excalidraw`)
- Full 7-dimension brief (same format as a normal invocation)
- List of flagged dimensions that must be present (e.g., "⑤ Training details, ⑦ Limitation note")

**How to proceed:**
1. Read the existing diagram JSON to understand the current layout and element positions
2. Re-generate the diagram using the full 7-dimension brief as the content source of truth
3. Ensure the flagged dimensions are visibly prominent — not just technically present
4. Preserve the overall layout structure (pipeline orientation, color vocabulary, approximate element positions) unless a structural change is required to include a flagged dimension
5. Do NOT change elements associated with dimensions that were NOT flagged. An element is "already correct" if its dimension was not in the flagged list provided by the invoker — preserve its text content, position, and styling exactly.

**This is not surgical JSON editing.** It is a full-brief regeneration that uses the existing
diagram as layout context and the brief as content authority, with deliberate focus on the
flagged items.

**For comparison diagram corrections (Pattern J targeted edit):**
The invocation will include Phase 2 analysis items instead of a 7-dimension brief. Use these as the content authority:
- If the correction affects a specific paper's card (Core Insight, Key Choices, or result badges): re-generate that paper's column using its per-paper sentence (Phase 2 item 1), Key Choices (Phase 2 item 6), and result badges (Phase 2 item 4) as the source.
- If the correction affects a shared section (Axes ③ or Performance Landscape ④): re-generate that section using Phase 2 items 3–4 as the source.
- Do NOT re-generate sections that are not flagged.

After saving the corrected diagram, run the **Render & Validate** loop (same process as after any fresh diagram generation). The correction is not complete until the rendered PNG confirms the flagged dimensions are visibly present and no new visual defects were introduced.

---

## Shape Meaning

Choose shape based on what it represents—or use no shape at all:

| Concept Type | Shape | Why |
|--------------|-------|-----|
| Labels, descriptions, details | **none** (free-floating text) | Typography creates hierarchy |
| Section titles, annotations | **none** (free-floating text) | Font size/weight is enough |
| Markers on a timeline | small `ellipse` (10-20px) | Visual anchor, not container |
| Start, trigger, input | `ellipse` | Soft, origin-like |
| End, output, result | `ellipse` | Completion, destination |
| Decision, condition | `diamond` | Classic decision symbol |
| Process, action, step | `rectangle` | Contained action |
| Abstract state, context | overlapping `ellipse` | Fuzzy, cloud-like |
| Hierarchy node | lines + text (no boxes) | Structure through lines |

**Rule**: Default to no container. Add shapes only when they carry meaning. Aim for <30% of text elements to be inside containers.

---

## Color as Meaning

Colors encode information, not decoration. Every color choice should come from `references/color-palette.md` — the semantic shape colors, text hierarchy colors, and evidence artifact colors are all defined there.

**Key principles:**
- Each semantic purpose (start, end, decision, AI, error, etc.) has a specific fill/stroke pair
- Free-floating text uses color for hierarchy (titles, subtitles, details — each at a different level)
- Evidence artifacts (code snippets, JSON examples) use their own dark background + colored text scheme
- Always pair a darker stroke with a lighter fill for contrast

**Do not invent new colors.** If a concept doesn't fit an existing semantic category, use Primary/Neutral or Secondary.

---

## Modern Aesthetics

For clean, professional diagrams:

### Roughness
- `roughness: 0` — Clean, crisp edges. Use for modern/technical diagrams.
- `roughness: 1` — Hand-drawn, organic feel. Use for brainstorming/informal diagrams.

**Default to 0** for most professional use cases.

### Stroke Width
- `strokeWidth: 1` — Thin, elegant. Good for lines, dividers, subtle connections.
- `strokeWidth: 2` — Standard. Good for shapes and primary arrows.
- `strokeWidth: 3` — Bold. Use sparingly for emphasis (main flow line, key connections).

### Opacity
**Always use `opacity: 100` for all elements.** Use color, size, and stroke width to create hierarchy instead of transparency.

### Small Markers Instead of Shapes
Instead of full shapes, use small dots (10-20px ellipses) as:
- Timeline markers
- Bullet points
- Connection nodes
- Visual anchors for free-floating text

---

## Layout Principles

### Hierarchy Through Scale
- **Hero**: 300×150 - visual anchor, most important
- **Primary**: 180×90
- **Secondary**: 120×60
- **Small**: 60×40

### Whitespace = Importance
The most important element has the most empty space around it (200px+).

### Flow Direction
Guide the eye: typically left→right or top→bottom for sequences, radial for hub-and-spoke.

### Connections Required
Position alone doesn't show relationships. If A relates to B, there must be an arrow.

---

## Text Rules

**CRITICAL**: The JSON `text` property contains ONLY readable words.

```json
{
  "id": "myElement1",
  "text": "Start",
  "originalText": "Start"
}
```

Settings: `fontSize: 16`, `fontFamily: 3`, `textAlign: "center"`, `verticalAlign: "middle"`

---

## JSON Structure

```json
{
  "type": "excalidraw",
  "version": 2,
  "source": "https://excalidraw.com",
  "elements": [...],
  "appState": {
    "viewBackgroundColor": "#ffffff",
    "gridSize": 20
  },
  "files": {}
}
```

## Element Templates

See `references/element-templates.md` for copy-paste JSON templates for each element type (text, line, dot, rectangle, arrow). Pull colors from `references/color-palette.md` based on each element's semantic purpose.

---

## Output

After generating the Excalidraw JSON (whether a fresh diagram or a targeted correction pass), save it to disk **before** running the Render & Validate loop:

1. **Fresh diagram**: Use the Write tool to save to the path specified by the invoker (e.g., `Artefacts/{PAPER_ID}.excalidraw` or `Artefacts/compare-{ID1}-{ID2}[...].excalidraw`)
2. **Targeted correction pass**: Overwrite the input file at the same path that was provided in the invocation signature — do NOT create a new file
3. Create the `Artefacts/` directory first if it does not exist (use `mkdir -p Artefacts/` via Bash if needed)

The save must happen before Render & Validate so that the render step reads from the actual file on disk.

---

## Render & Validate (MANDATORY)

You cannot judge a diagram from JSON alone. After generating or editing the Excalidraw JSON, you MUST render it to PNG, view the image, and fix what you see — in a loop until it's right. This is a core part of the workflow, not a final check.

### How to Render

```bash
cd .claude/skills/excalidraw/references && uv run python render_excalidraw.py <path-to-file.excalidraw>
```

**Output PNG:** saved at `<same-directory-as-input>/<filename>.png` — same path as the `.excalidraw` file but with `.png` extension. Example: input `Artefacts/1706.03762.excalidraw` → output `Artefacts/1706.03762.png`. Use the Read tool on this PNG path to view the rendered diagram.

This outputs a PNG next to the `.excalidraw` file. Then use the **Read tool** on the PNG to actually view it.

### The Loop

After generating the initial JSON, run this cycle:

**1. Render & View** — Run the render script, then Read the PNG.

**2. Audit against your original vision** — Before looking for bugs, compare the rendered result to what you designed in Steps 1-4. Ask:
- Does the visual structure match the conceptual structure you planned?
- Does each section use the pattern you intended (fan-out, convergence, timeline, etc.)?
- Does the eye flow through the diagram in the order you designed?
- Is the visual hierarchy correct — hero elements dominant, supporting elements smaller?
- For technical diagrams: are the evidence artifacts (code snippets, data examples) readable and properly placed?

**3. Check for visual defects:**
- Text clipped by or overflowing its container
- Text or shapes overlapping other elements
- Arrows crossing through elements instead of routing around them
- Arrows landing on the wrong element or pointing into empty space
- Labels floating ambiguously (not clearly anchored to what they describe)
- Uneven spacing between elements that should be evenly spaced
- Sections with too much whitespace next to sections that are too cramped
- Text too small to read at the rendered size
- Overall composition feels lopsided or unbalanced

**For comparison/side-by-side diagrams — additionally verify these coordinate rules:**
- All column widths are identical (compute from Pattern J formula; read actual pixel values — must match exactly)
- Every paired row (Core Insight boxes, Key Choices boxes, badge rows across all N columns) shares the **same Y coordinate** — check each pair explicitly by comparing `y` values
- All full-width containers (sections ①, ③, ④) use exactly `width=2540`, `x=60`
- Column x-positions follow the formula: `x_i = 60 + (i-1) × (col_width + 40)`

If any of these fail, fix them before continuing to Step 4.

**4. Fix** — Edit the JSON to address everything you found. Common fixes:
- Widen containers when text is clipped
- Adjust `x`/`y` coordinates to fix spacing and alignment
- Add intermediate waypoints to arrow `points` arrays to route around elements
- Reposition labels closer to the element they describe
- Resize elements to rebalance visual weight across sections

**5. Re-render & re-view** — Run the render script again and Read the new PNG.

**6. Repeat** — Keep cycling until the diagram passes both the vision check (Step 2) and the defect check (Step 3). Typically takes 2-4 iterations. Don't stop after one pass just because there are no critical bugs — if the composition could be better, improve it.

**Maximum 4 render-fix cycles.** If issues persist after 4 cycles, save the best available version and report the remaining issues to the invoker. Do not continue cycling.

### When to Stop

The loop is done when:
- The rendered diagram matches the conceptual design from your planning steps
- No text is clipped, overlapping, or unreadable
- Arrows route cleanly and connect to the right elements
- Spacing is consistent and the composition is balanced
- You'd be comfortable showing it to someone without caveats

**After the loop completes:** run the **Quality Checklist** section (below) as a final gate. If any checklist items fail, fix them and re-render once before returning to the invoker.

### First-Time Setup
If the render script hasn't been set up yet:
```bash
cd .claude/skills/excalidraw/references
uv sync
uv run playwright install chromium
```

---

## Quality Checklist

### Depth & Evidence (Check First for Technical Diagrams)
1. **Research done**: Did you look up actual specs, formats, event names?
2. **Evidence artifacts**: Are there code snippets, JSON examples, or real data?
3. **Multi-zoom**: Does it have summary flow + section boundaries + detail?
4. **Concrete over abstract**: Real content shown, not just labeled boxes?
5. **Educational value**: Could someone learn something concrete from this?

### Conceptual
6. **Isomorphism**: Does each visual structure mirror its concept's behavior?
7. **Argument**: Does the diagram SHOW something text alone couldn't?
8. **Variety**: Does each major concept use a different visual pattern?
9. **No uniform containers**: Avoided card grids and equal boxes?

### Container Discipline
10. **Minimal containers**: Could any boxed element work as free-floating text instead?
11. **Lines as structure**: Are tree/timeline patterns using lines + text rather than boxes?
12. **Typography hierarchy**: Are font size and color creating visual hierarchy (reducing need for boxes)?

### Structural
13. **Connections**: Every relationship has an arrow or line
14. **Flow**: Clear visual path for the eye to follow
15. **Hierarchy**: Important elements are larger/more isolated

### Technical
16. **Text clean**: `text` contains only readable words
17. **Font**: `fontFamily: 3`
18. **Roughness**: `roughness: 0` for clean/modern (unless hand-drawn style requested)
19. **Opacity**: `opacity: 100` for all elements (no transparency)
20. **Container ratio**: <30% of text elements should be inside containers

### Visual Validation (Render Required)
21. **Rendered to PNG**: Diagram has been rendered and visually inspected
22. **No text overflow**: All text fits within its container
23. **No overlapping elements**: Shapes and text don't overlap unintentionally
24. **Even spacing**: Similar elements have consistent spacing
25. **Arrows land correctly**: Arrows connect to intended elements without crossing others
26. **Readable at export size**: Text is legible in the rendered PNG
27. **Balanced composition**: No large empty voids or overcrowded regions

### AI Research Paper Diagrams — Additional Checks

For single-paper diagrams (Pattern A–I):
- CORE INSIGHT box has eyebrow label "CORE INSIGHT" and `width ≥ 1500` **(single-paper diagrams only)**. For Pattern J synthesis diagrams: each CORE INSIGHT box must have `width = col_width` (from `floor((2600 - 120 - (N-1)×40) / N)`) — do not apply the 1500px minimum to Pattern J.
- At least 2 result badge elements use `backgroundColor: "#a7f3d0"`
- At least one limitation/scope element uses `strokeColor: "#ef4444"` (red stroke)
- If paper has novel components: at least one ★ symbol appears on a pipeline element

For multi-paper synthesis diagrams (Pattern J):
- Section ① has at least one element with `strokeColor: "#60a5fa"`
- Section ③ has at least one element with `strokeColor: "#f59e0b"`
- Section ④ has at least one element with `strokeColor: "#10b981"`
- Count of "CORE INSIGHT" eyebrow elements equals N_successful (the count of successfully processed papers passed to the skill — excludes 404-skipped papers, which appear in the filename but not as columns)
- All Core Insight boxes share identical `y` coordinate and identical height
- All Key Choices boxes share identical `y` coordinate and identical height
- All result badge rows share identical `y` coordinates across columns
- Sections ①, ③, ④ each use `x=60, width=2540`
