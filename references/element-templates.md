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

**Rectangle text sizing**: Usable text area = `(width - 40) × (height - 40)` (20px padding each side). For the 180×90 rectangle above, usable area is 140×50. At fontSize 16 (charWidth ~9.6): max ~14 chars/line, max 2 lines.

## Text (centered in shape)
```json
{
  "type": "text",
  "id": "text1",
  "x": 130, "y": 132,
  "width": 140, "height": 20,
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

**Text sizing rules for bound text:**
- `width` = usable width of the parent container (see padding rules in SKILL.md)
- `height` = `lineCount × fontSize × lineHeight` (e.g., 2 lines at fontSize 16 → `2 × 16 × 1.25 = 40`)
- For multi-line text, insert `\n` at word boundaries. Keep both `text` and `originalText` identical.
- The `x`/`y` position of bound text is auto-calculated by the renderer — set `textAlign` and `verticalAlign` and the renderer will position it inside the container.

## Text (wrapped, multi-line in rectangle)
```json
{
  "type": "rectangle",
  "id": "multiline_rect",
  "x": 100, "y": 100, "width": 260, "height": 80,
  "strokeColor": "<stroke>",
  "backgroundColor": "<fill>",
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
  "boundElements": [{"id": "multiline_text", "type": "text"}],
  "link": null,
  "locked": false,
  "roundness": {"type": 3}
}
```
```json
{
  "type": "text",
  "id": "multiline_text",
  "x": 120, "y": 110,
  "width": 220, "height": 52,
  "text": "Calculate overloads\nin BOTH directions",
  "originalText": "Calculate overloads\nin BOTH directions",
  "fontSize": 14,
  "fontFamily": 3,
  "textAlign": "center",
  "verticalAlign": "middle",
  "strokeColor": "<text color>",
  "backgroundColor": "transparent",
  "fillStyle": "solid",
  "strokeWidth": 1,
  "strokeStyle": "solid",
  "roughness": 0,
  "opacity": 100,
  "angle": 0,
  "seed": 11112,
  "version": 1,
  "versionNonce": 22223,
  "isDeleted": false,
  "groupIds": [],
  "boundElements": null,
  "link": null,
  "locked": false,
  "containerId": "multiline_rect",
  "lineHeight": 1.25
}
```

**Sizing calculation for above:**
- Rectangle 260×80 → usable text area: `220 × 40` (20px padding each side)
- fontSize 14 → charWidth = 8.4px → max 26 chars/line
- "Calculate overloads in BOTH directions" = 38 chars → wrap to 2 lines
- 2 lines × 14 × 1.25 = 35px text height → set `height: 35` (fits in 40px usable)
- Text `width: 220` matches usable width

## Diamond (decision node)
```json
{
  "type": "diamond",
  "id": "decision1",
  "x": 100, "y": 100, "width": 240, "height": 140,
  "strokeColor": "<stroke from palette>",
  "backgroundColor": "<fill from palette>",
  "fillStyle": "solid",
  "strokeWidth": 2,
  "strokeStyle": "solid",
  "roughness": 0,
  "opacity": 100,
  "angle": 0,
  "seed": 88888,
  "version": 1,
  "versionNonce": 88889,
  "isDeleted": false,
  "groupIds": [],
  "boundElements": [{"id": "decision1_text", "type": "text"}],
  "link": null,
  "locked": false
}
```
```json
{
  "type": "text",
  "id": "decision1_text",
  "x": 153, "y": 153,
  "width": 105, "height": 35,
  "text": "Is it a\nLine?",
  "originalText": "Is it a\nLine?",
  "fontSize": 14,
  "fontFamily": 3,
  "textAlign": "center",
  "verticalAlign": "middle",
  "strokeColor": "<text color>",
  "backgroundColor": "transparent",
  "fillStyle": "solid",
  "strokeWidth": 1,
  "strokeStyle": "solid",
  "roughness": 0,
  "opacity": 100,
  "angle": 0,
  "seed": 88890,
  "version": 1,
  "versionNonce": 88891,
  "isDeleted": false,
  "groupIds": [],
  "boundElements": null,
  "link": null,
  "locked": false,
  "containerId": "decision1",
  "lineHeight": 1.25
}
```

**⚠️ DIAMOND TEXT WARNING**: Diamonds have only ~44% usable area. A 240×140 diamond fits text in roughly a 105×62 area. At fontSize 14 (charWidth 8.4), that's only ~12 chars/line. **Keep diamond text SHORT** (2-5 words) or make the diamond very large. If the text doesn't fit, use a larger diamond or move detail text to an annotation outside the diamond.

## Ellipse (start/end node)
```json
{
  "type": "ellipse",
  "id": "start_node",
  "x": 100, "y": 100, "width": 220, "height": 70,
  "strokeColor": "<stroke from palette>",
  "backgroundColor": "<fill from palette>",
  "fillStyle": "solid",
  "strokeWidth": 2,
  "strokeStyle": "solid",
  "roughness": 0,
  "opacity": 100,
  "angle": 0,
  "seed": 99999,
  "version": 1,
  "versionNonce": 99998,
  "isDeleted": false,
  "groupIds": [],
  "boundElements": [{"id": "start_text", "type": "text"}],
  "link": null,
  "locked": false
}
```
```json
{
  "type": "text",
  "id": "start_text",
  "x": 125, "y": 117,
  "width": 119, "height": 35,
  "text": "Expected Loading\nCalculated",
  "originalText": "Expected Loading\nCalculated",
  "fontSize": 14,
  "fontFamily": 3,
  "textAlign": "center",
  "verticalAlign": "middle",
  "strokeColor": "<text color>",
  "backgroundColor": "transparent",
  "fillStyle": "solid",
  "strokeWidth": 1,
  "strokeStyle": "solid",
  "roughness": 0,
  "opacity": 100,
  "angle": 0,
  "seed": 99997,
  "version": 1,
  "versionNonce": 99996,
  "isDeleted": false,
  "groupIds": [],
  "boundElements": null,
  "link": null,
  "locked": false,
  "containerId": "start_node",
  "lineHeight": 1.25
}
```

**⚠️ ELLIPSE TEXT WARNING**: Ellipses have ~54% usable area. A 220×70 ellipse fits text in roughly a 119×38 area. At fontSize 14, that's ~14 chars/line. Keep ellipse text concise or use a wider ellipse. For 2 lines, ensure the ellipse height is at least `(textHeight / 0.54) + 10`.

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
