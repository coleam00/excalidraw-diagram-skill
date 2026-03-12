import math

def calculate_excalidraw_bounds(
    text: str, 
    font_family: int, 
    font_size: int, 
    current_width: float | None = None, 
    current_height: float | None = None
) -> dict:
    """
    Calculates the exact pixel width and height required for a text block in Excalidraw.
    
    Args:
        text: The text to be rendered.
        font_family: Excalidraw font code: 1 (Virgil), 2 (Helvetica), or 3 (Cascadia).
        font_size: The font size in pixels.
        current_width: The current width of the element in the JSON.
        current_height: The current height of the element in the JSON.
        
    Returns:
        dict: A dictionary containing 'reqWidth', 'reqHeight', 'overflowDetected', and 'error' (if overflow).
    """
    # 1. Constants
    PADDING_X = 12
    PADDING_Y = 12
    LINE_HEIGHT_MULTIPLIER = 1.25
    
    # 2. Font Metrics Approximation
    font_width_multipliers = {
        1: 0.6,  # Virgil
        2: 0.55, # Helvetica
        3: 0.6,  # Cascadia (Monospace)
    }
    
    char_width_multiplier = font_width_multipliers.get(font_family, 0.6)
    
    # 3. Handle Multi-line text
    lines = text.split('\n')
    max_line_width = 0
    
    for line in lines:
        line_width = len(line) * font_size * char_width_multiplier
        if line_width > max_line_width:
            max_line_width = line_width
            
    # 4. Calculate total height
    total_text_height = (font_size * LINE_HEIGHT_MULTIPLIER) * len(lines)
    
    # 5. Apply padding, 5% safety buffer, and round up
    req_width = math.ceil((max_line_width + (PADDING_X * 2)) * 1.05)
    req_height = math.ceil((total_text_height + (PADDING_Y * 2)) * 1.05)
    
    # 6. Overflow detection
    overflow_detected = False
    error_msg = None
    
    if current_width is not None and current_width < req_width:
        overflow_detected = True
    if current_height is not None and current_height < req_height:
        overflow_detected = True
        
    if overflow_detected:
        error_msg = (
            f"Text overflow detected. Actual: {current_width}x{current_height}, "
            f"Required: {req_width}x{req_height}. "
            f"ACTION: Please use these exact required dimensions for the element."
        )
    
    result = {
        "reqWidth": req_width,
        "reqHeight": req_height,
        "overflowDetected": overflow_detected
    }
    
    if error_msg:
        result["error"] = error_msg
        
    return result
