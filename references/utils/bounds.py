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
    Returns both the tight text bounds and the recommended container bounds.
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
            
    # 4. Calculate tight text height (without padding)
    # This is the actual height occupied by the lines of text
    text_height = (font_size * LINE_HEIGHT_MULTIPLIER) * len(lines)
    text_width = max_line_width
    
    # 5. Calculate recommended container bounds (with padding and buffer)
    # We use a 10% safety buffer for height to ensure the renderer has room to center
    container_width = math.ceil((text_width + (PADDING_X * 2)) * 1.05)
    container_height = math.ceil((text_height + (PADDING_Y * 2)) * 1.10)
    
    # 6. Overflow detection (if current bounds were provided)
    overflow_detected = False
    if current_width is not None and current_width < math.ceil(text_width):
        overflow_detected = True
    if current_height is not None and current_height < math.ceil(text_height):
        overflow_detected = True
    
    return {
        "textWidth": math.ceil(text_width),
        "textHeight": math.ceil(text_height),
        "containerWidth": container_width,
        "containerHeight": container_height,
        "overflowDetected": overflow_detected
    }
