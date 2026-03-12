import math

def detect_collisions(elements: list[dict], min_gap: float = 20.0) -> list[str]:
    """
    Identifies overlapping elements and provides resolution suggestions.
    
    Args:
        elements: List of Excalidraw elements.
        min_gap: Minimum desired gap between elements.
        
    Returns:
        list[str]: List of human/AI-readable error messages with suggestions.
    """
    errors = []
    
    # Filter out deleted elements and non-spatial elements (like arrows which are handled by bindings)
    spatial_els = [
        el for el in elements 
        if not el.get("isDeleted") and el.get("type") not in ("arrow", "line")
    ]
    
    for i in range(len(spatial_els)):
        for j in range(i + 1, len(spatial_els)):
            el1 = spatial_els[i]
            el2 = spatial_els[j]
            
            # Get bounding boxes
            x1, y1 = el1.get("x", 0), el1.get("y", 0)
            w1, h1 = el1.get("width", 0), el1.get("height", 0)
            
            x2, y2 = el2.get("x", 0), el2.get("y", 0)
            w2, h2 = el2.get("width", 0), el2.get("height", 0)
            
            # Check for overlap with min_gap buffer
            
            # EXCEPTION: Ignore text elements inside their containers
            if el1.get("type") == "text" and el1.get("containerId") == el2.get("id"):
                continue
            if el2.get("type") == "text" and el2.get("containerId") == el1.get("id"):
                continue
            
            # NEW EXCEPTION: If one element is entirely inside the other's bounding box, ignore it
            # This handles cases like Text-in-Box, Box-in-Box (evidence artifacts), etc.
            x1, y1, w1, h1 = el1.get("x", 0), el1.get("y", 0), el1.get("width", 0), el1.get("height", 0)
            x2, y2, w2, h2 = el2.get("x", 0), el2.get("y", 0), el2.get("width", 0), el2.get("height", 0)
            
            # Check if el1 is inside el2
            if (x1 >= x2 and y1 >= y2 and (x1 + w1) <= (x2 + w2) and (y1 + h1) <= (y2 + h2)):
                continue
            # Check if el2 is inside el1
            if (x2 >= x1 and y2 >= y1 and (x2 + w2) <= (x1 + w1) and (y2 + h2) <= (y1 + h1)):
                continue
                
            overlap_x = (x1 < x2 + w2 + min_gap) and (x1 + w1 + min_gap > x2)
            overlap_y = (y1 < y2 + h2 + min_gap) and (y1 + h1 + min_gap > y2)
            
            if overlap_x and overlap_y:
                # Collision detected!
                # Calculate required shifts to resolve
                
                # Shift el2 to the right of el1
                shift_right = (x1 + w1 + min_gap) - x2
                # Shift el2 to the left of el1
                shift_left = x2 - (x1 - w2 - min_gap) # Actually x2 - (x1 - w2 - min_gap) is the distance to move left
                shift_left = (x2 + w2 + min_gap) - x1 # Correction: distance to clear el1 to the left
                
                # We suggest the smallest positive shift
                # For simplicity in AI instructions, we'll suggest shifting the second element
                
                id1 = el1.get("id", "unknown")
                id2 = el2.get("id", "unknown")
                
                msg = (
                    f"Collision detected between '{id1}' and '{id2}'. "
                    f"ACTION: Resolve by shifting '{id2}' by approximately +{math.ceil(shift_right)}px X "
                    f"or other coordinate adjustments to maintain a {min_gap}px gap."
                )
                errors.append(msg)
                
    return errors
