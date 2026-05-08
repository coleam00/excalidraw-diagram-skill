# Element Templates

Copy-paste JSON templates for each Excalidraw element type. The `strokeColor` and `backgroundColor` values are placeholders — always pull actual colors from `color-palette.md` based on the element's semantic purpose.

## Free-Floating Text (no container)
```json
{
  "type": "text",
  "id": "label1",
  "x": 100, "y": 100,
  "width": 200, "height": 25,
  "text": "Section Title",
  "originalText": "Section Title",
  "fontSize": 20,
  "fontFamily": 3,
  "textAlign": "left",
  "verticalAlign": "top",
  "strokeColor": "<title color from palette>",
  "backgroundColor": "transparent",
  "fillStyle": "solid",
  "strokeWidth": 1,
  "strokeStyle": "solid",
  "roughness": 0,
  "opacity": 100,
  "angle": 0,
  "seed": 11111,
  "version": 1,
  "versionNonce": 22222,
  "isDeleted": false,
  "groupIds": [],
  "boundElements": null,
  "link": null,
  "locked": false,
  "containerId": null,
  "lineHeight": 1.25
}
```

## Font Families

Excalidraw supports three built-in font families. Set `fontFamily` to one of:

| Value | Name | Style | Best For |
|-------|------|-------|----------|
| `1` | Virgil | Hand-drawn (Comic Sans-like) | Informal diagrams, brainstorming, playful UI |
| `2` | Helvetica | Clean sans-serif | Professional diagrams, presentations |
| `3` | Cascadia | Monospace | Code, technical diagrams, data tables (default) |

**Examples**:
```json
{"fontFamily": 1, "text": "Hand-drawn style"}
{"fontFamily": 2, "text": "Clean professional look"}
{"fontFamily": 3, "text": "Monospace technical"}
```

## Line (structural, not arrow)
```json
{
  "type": "line",
  "id": "line1",
  "x": 100, "y": 100,
  "width": 0, "height": 200,
  "strokeColor": "<structural line color from palette>",
  "backgroundColor": "transparent",
  "fillStyle": "solid",
  "strokeWidth": 2,
  "strokeStyle": "solid",
  "roughness": 0,
  "opacity": 100,
  "angle": 0,
  "seed": 44444,
  "version": 1,
  "versionNonce": 55555,
  "isDeleted": false,
  "groupIds": [],
  "boundElements": null,
  "link": null,
  "locked": false,
  "points": [[0, 0], [0, 200]]
}
```

## Small Marker Dot
```json
{
  "type": "ellipse",
  "id": "dot1",
  "x": 94, "y": 94,
  "width": 12, "height": 12,
  "strokeColor": "<marker dot color from palette>",
  "backgroundColor": "<marker dot color from palette>",
  "fillStyle": "solid",
  "strokeWidth": 1,
  "strokeStyle": "solid",
  "roughness": 0,
  "opacity": 100,
  "angle": 0,
  "seed": 66666,
  "version": 1,
  "versionNonce": 77777,
  "isDeleted": false,
  "groupIds": [],
  "boundElements": null,
  "link": null,
  "locked": false
}
```

## Rectangle
```json
{
  "type": "rectangle",
  "id": "elem1",
  "x": 100, "y": 100, "width": 180, "height": 90,
  "strokeColor": "<stroke from palette based on semantic purpose>",
  "backgroundColor": "<fill from palette based on semantic purpose>",
  "fillStyle": "solid",
  "strokeWidth": 2,
  "strokeStyle": "solid",
  "roughness": 0,
  "opacity": 100,
  "angle": 0,
  "seed": 12345,
  "version": 1,
  "versionNonce": 67890,
  "isDeleted": false,
  "groupIds": [],
  "boundElements": [{"id": "text1", "type": "text"}],
  "link": null,
  "locked": false,
  "roundness": {"type": 3}
}
```

## Text (centered in shape)
```json
{
  "type": "text",
  "id": "text1",
  "x": 130, "y": 132,
  "width": 120, "height": 25,
  "text": "Process",
  "originalText": "Process",
  "fontSize": 16,
  "fontFamily": 3,
  "textAlign": "center",
  "verticalAlign": "middle",
  "strokeColor": "<text color — match parent shape's stroke or use 'on light/dark fills' from palette>",
  "backgroundColor": "transparent",
  "fillStyle": "solid",
  "strokeWidth": 1,
  "strokeStyle": "solid",
  "roughness": 0,
  "opacity": 100,
  "angle": 0,
  "seed": 11111,
  "version": 1,
  "versionNonce": 22222,
  "isDeleted": false,
  "groupIds": [],
  "boundElements": null,
  "link": null,
  "locked": false,
  "containerId": "elem1",
  "lineHeight": 1.25
}
```

## Arrow
```json
{
  "type": "arrow",
  "id": "arrow1",
  "x": 282, "y": 145, "width": 118, "height": 0,
  "strokeColor": "<arrow color — typically matches source element's stroke from palette>",
  "backgroundColor": "transparent",
  "fillStyle": "solid",
  "strokeWidth": 2,
  "strokeStyle": "solid",
  "roughness": 0,
  "opacity": 100,
  "angle": 0,
  "seed": 33333,
  "version": 1,
  "versionNonce": 44444,
  "isDeleted": false,
  "groupIds": [],
  "boundElements": null,
  "link": null,
  "locked": false,
  "points": [[0, 0], [118, 0]],
  "startBinding": {"elementId": "elem1", "focus": 0, "gap": 2},
  "endBinding": {"elementId": "elem2", "focus": 0, "gap": 2},
  "startArrowhead": null,
  "endArrowhead": "arrow"
}
```

For curves: use 3+ points in `points` array.

### Arrow Binding (Critical — bidirectional wiring)

Arrows must be wired **bidirectionally** to anchor properly. If you only set `startBinding`/`endBinding` on the arrow, it will float and drift when elements are moved.

**Step 1 — Arrow properties** (shown above): `startBinding` and `endBinding` point to the connected element IDs.

**Step 2 — Source/target shape `boundElements`**: Both connected shapes must also list the arrow in their own `boundElements` array:

```json
// On elem1 (source shape)
"boundElements": [
  {"id": "text1", "type": "text"},
  {"id": "arrow1", "type": "arrow"}
]

// On elem2 (target shape)
"boundElements": [
  {"id": "text2", "type": "text"},
  {"id": "arrow1", "type": "arrow"}
]
```

**Complete 3-element wired example** (rectangle → arrow → rectangle):
```json
[
  {
    "type": "rectangle", "id": "box1",
    "x": 100, "y": 100, "width": 140, "height": 60,
    "boundElements": [{"id": "lbl1", "type": "text"}, {"id": "arr1", "type": "arrow"}],
    "strokeColor": "#1e1e1e", "backgroundColor": "#a5d8ff",
    "fillStyle": "solid", "strokeWidth": 2, "roughness": 0,
    "seed": 1, "version": 1, "versionNonce": 1,
    "isDeleted": false, "groupIds": [], "link": null, "locked": false,
    "roundness": {"type": 3}
  },
  {
    "type": "text", "id": "lbl1",
    "x": 130, "y": 120, "width": 80, "height": 20,
    "text": "Source", "originalText": "Source",
    "fontSize": 16, "fontFamily": 3,
    "textAlign": "center", "verticalAlign": "middle",
    "containerId": "box1",
    "strokeColor": "#1e1e1e", "backgroundColor": "transparent",
    "fillStyle": "solid", "strokeWidth": 1, "roughness": 0,
    "seed": 2, "version": 1, "versionNonce": 2,
    "isDeleted": false, "groupIds": [], "boundElements": null, "link": null, "locked": false,
    "lineHeight": 1.25
  },
  {
    "type": "arrow", "id": "arr1",
    "x": 242, "y": 130, "width": 100, "height": 0,
    "points": [[0, 0], [100, 0]],
    "startBinding": {"elementId": "box1", "focus": 0, "gap": 2},
    "endBinding": {"elementId": "box2", "focus": 0, "gap": 2},
    "startArrowhead": null, "endArrowhead": "arrow",
    "strokeColor": "#1e1e1e", "backgroundColor": "transparent",
    "fillStyle": "solid", "strokeWidth": 2, "roughness": 0,
    "seed": 3, "version": 1, "versionNonce": 3,
    "isDeleted": false, "groupIds": [], "boundElements": null, "link": null, "locked": false
  },
  {
    "type": "rectangle", "id": "box2",
    "x": 342, "y": 100, "width": 140, "height": 60,
    "boundElements": [{"id": "lbl2", "type": "text"}, {"id": "arr1", "type": "arrow"}],
    "strokeColor": "#1e1e1e", "backgroundColor": "#b2f2bb",
    "fillStyle": "solid", "strokeWidth": 2, "roughness": 0,
    "seed": 4, "version": 1, "versionNonce": 4,
    "isDeleted": false, "groupIds": [], "link": null, "locked": false,
    "roundness": {"type": 3}
  },
  {
    "type": "text", "id": "lbl2",
    "x": 372, "y": 120, "width": 80, "height": 20,
    "text": "Target", "originalText": "Target",
    "fontSize": 16, "fontFamily": 3,
    "textAlign": "center", "verticalAlign": "middle",
    "containerId": "box2",
    "strokeColor": "#1e1e1e", "backgroundColor": "transparent",
    "fillStyle": "solid", "strokeWidth": 1, "roughness": 0,
    "seed": 5, "version": 1, "versionNonce": 5,
    "isDeleted": false, "groupIds": [], "boundElements": null, "link": null, "locked": false,
    "lineHeight": 1.25
  }
]
```

**`focus` parameter**: Controls where on the edge the arrow attaches. `-1` = left edge, `0` = center, `1` = right edge. Use non-zero values to avoid arrows crossing through text inside shapes.

## Frame (grouping container)
```json
{
  "type": "frame",
  "id": "frame1",
  "x": 50, "y": 50,
  "width": 600, "height": 400,
  "strokeColor": "#1e1e1e",
  "backgroundColor": "transparent",
  "fillStyle": "solid",
  "strokeWidth": 1,
  "strokeStyle": "solid",
  "roughness": 0,
  "opacity": 100,
  "angle": 0,
  "seed": 99999,
  "version": 1,
  "versionNonce": 88888,
  "isDeleted": false,
  "groupIds": [],
  "boundElements": null,
  "link": null,
  "locked": false,
  "name": "Frame Title"
}
```

**Key properties:**
- `name`: The frame label displayed at the top-left corner
- Elements inside the frame should have `"frameId": "frame1"` to associate them
- Frame provides a visual grouping container with a label — use for swimlanes, sections, modules

### Swimlane Pattern

Use frames to create swimlane diagrams (parallel processes, team responsibilities):

```json
[
  {
    "type": "frame", "id": "lane1",
    "x": 50, "y": 50, "width": 500, "height": 350,
    "name": "Frontend",
    "strokeColor": "#1e1e1e", "backgroundColor": "#e7f5ff",
    "fillStyle": "solid", "strokeWidth": 1, "roughness": 0,
    "seed": 1, "version": 1, "versionNonce": 1,
    "isDeleted": false, "groupIds": [], "boundElements": null, "link": null, "locked": false
  },
  {
    "type": "frame", "id": "lane2",
    "x": 50, "y": 420, "width": 500, "height": 350,
    "name": "Backend",
    "strokeColor": "#1e1e1e", "backgroundColor": "#fff3e0",
    "fillStyle": "solid", "strokeWidth": 1, "roughness": 0,
    "seed": 2, "version": 1, "versionNonce": 2,
    "isDeleted": false, "groupIds": [], "boundElements": null, "link": null, "locked": false
  },
  {
    "type": "rectangle", "id": "step1",
    "x": 100, "y": 120, "width": 140, "height": 60,
    "frameId": "lane1",
    "boundElements": [{"id": "lbl1", "type": "text"}, {"id": "arr1", "type": "arrow"}],
    "strokeColor": "#1971c2", "backgroundColor": "#a5d8ff",
    "fillStyle": "solid", "strokeWidth": 2, "roughness": 0,
    "seed": 3, "version": 1, "versionNonce": 3,
    "isDeleted": false, "groupIds": [], "link": null, "locked": false,
    "roundness": {"type": 3}
  }
]
```

**Swimlane rules:**
- Each lane is a `frame` with a `name` (lane label) and distinct `backgroundColor`
- Elements inside a lane set `"frameId": "lane_id"` 
- Cross-lane arrows show inter-process communication
- Keep consistent vertical spacing across lanes for alignment
