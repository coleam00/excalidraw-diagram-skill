"""Validate Excalidraw JSON structure before rendering.

Catches structural errors that cause silent failures:
- Invalid element types (typos like "rectange")
- Duplicate element IDs
- Broken binding references (arrow points to non-existent element)
- Text containerId referencing non-existent element
- boundElements entries referencing non-existent IDs
- NaN/Infinity in position/size fields
- Missing required arrow properties

Usage:
    uv run python validate_excalidraw.py <file.excalidraw>
    uv run python validate_excalidraw.py --test
"""

from __future__ import annotations

import json
import sys
from pathlib import Path


VALID_TYPES = frozenset({
    "rectangle", "ellipse", "diamond", "text", "arrow", "line",
    "freedraw", "image", "frame", "magicframe", "webembed", "iframe",
})


def validate(data: dict) -> list[str]:
    """Validate Excalidraw JSON. Returns list of errors (empty = valid)."""
    errors: list[str] = []

    if not isinstance(data, dict):
        return ["Root is not a JSON object"]

    if data.get("type") != "excalidraw":
        errors.append(f"Expected type 'excalidraw', got '{data.get('type')}'")

    elements = data.get("elements")
    if not isinstance(elements, list):
        errors.append("'elements' must be an array")
        return errors

    if len(elements) == 0:
        errors.append("'elements' array is empty — nothing to render")
        return errors

    # Collect all IDs for cross-reference checks
    ids: dict[str, int] = {}  # id → first occurrence index
    for i, el in enumerate(elements):
        if not isinstance(el, dict):
            errors.append(f"Element [{i}] is not an object")
            continue

        eid = el.get("id", "")
        etype = el.get("type", "")

        # Check for duplicate IDs
        if eid:
            if eid in ids:
                errors.append(f"Duplicate ID '{eid}' at [{i}] and [{ids[eid]}]")
            else:
                ids[eid] = i

        # Check element type
        if etype and etype not in VALID_TYPES:
            errors.append(f"[{i}] id='{eid}': unknown type '{etype}' (typo?)")

        # Check for NaN/Infinity in numeric fields
        for field in ("x", "y", "width", "height"):
            val = el.get(field)
            if isinstance(val, float):
                if val != val:  # NaN check
                    errors.append(f"[{i}] id='{eid}': {field} is NaN")
                elif abs(val) == float("inf"):
                    errors.append(f"[{i}] id='{eid}': {field} is Infinity")

        # Arrow-specific checks
        if etype == "arrow":
            points = el.get("points")
            if points is not None:
                if not isinstance(points, list):
                    errors.append(f"[{i}] id='{eid}': 'points' must be an array")
                elif len(points) < 2:
                    errors.append(f"[{i}] id='{eid}': arrow needs at least 2 points")
                else:
                    for j, pt in enumerate(points):
                        if not isinstance(pt, list) or len(pt) != 2:
                            errors.append(f"[{i}] id='{eid}': points[{j}] must be [x, y]")

            # Check binding references
            for bind_field in ("startBinding", "endBinding"):
                binding = el.get(bind_field)
                if binding and isinstance(binding, dict):
                    ref_id = binding.get("elementId")
                    if ref_id and ref_id not in ids:
                        errors.append(
                            f"[{i}] id='{eid}': {bind_field}.elementId '{ref_id}' not found"
                        )

        # Text containerId check
        if etype == "text":
            container_id = el.get("containerId")
            if container_id and container_id not in ids:
                errors.append(
                    f"[{i}] id='{eid}': containerId '{container_id}' not found"
                )

        # boundElements cross-reference check
        bound = el.get("boundElements")
        if isinstance(bound, list):
            for j, b in enumerate(bound):
                if isinstance(b, dict):
                    ref_id = b.get("id")
                    if ref_id and ref_id not in ids:
                        errors.append(
                            f"[{i}] id='{eid}': boundElements[{j}].id '{ref_id}' not found"
                        )

        # frameId check
        frame_id = el.get("frameId")
        if frame_id and frame_id not in ids:
            errors.append(f"[{i}] id='{eid}': frameId '{frame_id}' not found")

    return errors


# ── Inline test cases ──────────────────────────────────────────────────

def _run_tests() -> bool:
    """Run built-in test cases. Returns True if all pass."""
    tests_passed = 0
    tests_failed = 0

    def check(name: str, data: dict, expect_errors: bool, contains: str = ""):
        nonlocal tests_passed, tests_failed
        errs = validate(data)
        ok = (len(errs) > 0) == expect_errors
        if contains:
            ok = ok and any(contains in e for e in errs)
        if ok:
            tests_passed += 1
            print(f"  ✅ {name}")
        else:
            tests_failed += 1
            print(f"  ❌ {name}")
            print(f"     Expected {'errors' if expect_errors else 'no errors'}, got: {errs[:3]}")

    print("Running validator tests...\n")

    # Test 1: Valid minimal file
    check("valid_minimal", {
        "type": "excalidraw", "version": 2,
        "elements": [{"id": "a", "type": "rectangle", "x": 0, "y": 0, "width": 100, "height": 50}],
        "appState": {}, "files": {}
    }, expect_errors=False)

    # Test 2: Typo in type name
    check("typo_type", {
        "type": "excalidraw", "version": 2,
        "elements": [{"id": "a", "type": "rectange", "x": 0, "y": 0, "width": 100, "height": 50}],
        "appState": {}, "files": {}
    }, expect_errors=True, contains="rectange")

    # Test 3: Duplicate IDs
    check("duplicate_id", {
        "type": "excalidraw", "version": 2,
        "elements": [
            {"id": "dup", "type": "rectangle", "x": 0, "y": 0, "width": 100, "height": 50},
            {"id": "dup", "type": "rectangle", "x": 200, "y": 0, "width": 100, "height": 50},
        ],
        "appState": {}, "files": {}
    }, expect_errors=True, contains="Duplicate")

    # Test 4: Broken binding reference
    check("broken_binding", {
        "type": "excalidraw", "version": 2,
        "elements": [
            {"id": "box1", "type": "rectangle", "x": 0, "y": 0, "width": 100, "height": 50},
            {"id": "arr1", "type": "arrow", "x": 100, "y": 25, "width": 100, "height": 0,
             "points": [[0, 0], [100, 0]],
             "startBinding": {"elementId": "box1", "focus": 0, "gap": 2},
             "endBinding": {"elementId": "nonexistent", "focus": 0, "gap": 2}},
        ],
        "appState": {}, "files": {}
    }, expect_errors=True, contains="nonexistent")

    # Test 5: NaN in position
    check("nan_position", {
        "type": "excalidraw", "version": 2,
        "elements": [{"id": "a", "type": "rectangle", "x": float("nan"), "y": 0, "width": 100, "height": 50}],
        "appState": {}, "files": {}
    }, expect_errors=True, contains="NaN")

    print(f"\n{tests_passed}/{tests_passed + tests_failed} tests passed")
    return tests_failed == 0


def main() -> None:
    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        ok = _run_tests()
        sys.exit(0 if ok else 1)

    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <file.excalidraw>", file=sys.stderr)
        print(f"       {sys.argv[0]} --test", file=sys.stderr)
        sys.exit(1)

    path = Path(sys.argv[1])
    if not path.exists():
        print(f"ERROR: File not found: {path}", file=sys.stderr)
        sys.exit(1)

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"ERROR: Invalid JSON: {e}", file=sys.stderr)
        sys.exit(1)

    errors = validate(data)
    if errors:
        print(f"❌ {len(errors)} error(s) in {path.name}:")
        for err in errors:
            print(f"  - {err}")
        sys.exit(1)
    else:
        print(f"✅ {path.name} is valid")
        sys.exit(0)


if __name__ == "__main__":
    main()
