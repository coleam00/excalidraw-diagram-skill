import sys
import json
from bounds import calculate_excalidraw_bounds

def main():
    try:
        # Read JSON from stdin
        input_data = json.load(sys.stdin)
        
        text = input_data.get("text", "")
        font_family = input_data.get("font_family", 1)
        font_size = input_data.get("font_size", 20)
        
        # Calculate
        result = calculate_excalidraw_bounds(text, font_family, font_size)
        
        # Output result as JSON
        print(json.dumps(result))
    except Exception as e:
        print(json.dumps({"error": str(e)}))
        sys.exit(1)

if __name__ == "__main__":
    main()
