# **Context Handover: Excalidraw Bounding Box Fix for Gemini CLI Skill**

## **1\. The Problem Statement**

Our current Gemini CLI skill generates Excalidraw JSON architecture diagrams. However, the AI relies on probabilistic guessing to determine the width and height properties of text elements and their parent containers. Because Excalidraw uses specific proportional and monospace fonts (Virgil, Helvetica, Cascadia), the AI's guesses are frequently incorrect.

**Symptom:** Text spills out of its bounding boxes, requiring manual user intervention to resize rectangles and ellipses.

**Goal:** Implement a deterministic tool (function calling) that the AI agent can invoke *before* generating the final Excalidraw JSON. This tool will calculate the exact pixel dimensions required for a given string of text.

## **2\. The Core Mathematical Logic (Validated)**

We have validated the exact math needed to mirror Excalidraw's internal rendering engine.

### **Constants**

* PADDING\_X: 12px (Internal horizontal padding)  
* PADDING\_Y: 12px (Internal vertical padding)  
* LINE\_HEIGHT\_MULTIPLIER: 1.25

### **Font Mapping (fontFamily integer to CSS)**

1. 1 \-\> Virgil (or 'Segoe Print', cursive fallback)  
2. 2 \-\> Helvetica (or Arial, sans-serif fallback)  
3. 3 \-\> Cascadia (or 'Fira Code', Consolas, monospace fallback)

### **Calculation Algorithm (Reference Implementation in JavaScript/Canvas)**

If the CLI extension runs in Node.js, use the canvas package. If Python, adapt this logic using Pillow (PIL).

function calculateBounds(text, fontSize, fontFamilyCode, ctx) {  
    // 1\. Set the correct font string on the canvas context  
    let fontString \= "";  
    switch(fontFamilyCode) {  
        case 1: fontString \= \`${fontSize}px 'Virgil', 'Segoe Print', cursive\`; break;  
        case 2: fontString \= \`${fontSize}px Helvetica, Arial, sans-serif\`; break;  
        case 3: fontString \= \`${fontSize}px 'Cascadia', 'Fira Code', Consolas, monospace\`; break;  
        default: fontString \= \`${fontSize}px 'Virgil', cursive\`;  
    }  
    ctx.font \= fontString;  
      
    // 2\. Handle Multi-line text  
    const lines \= text.split('\\n');  
    let maxWidth \= 0;  
      
    // 3\. Find the widest line  
    lines.forEach(line \=\> {  
        const metrics \= ctx.measureText(line);  
        if (metrics.width \> maxWidth) maxWidth \= metrics.width;  
    });

    // 4\. Calculate total height using Excalidraw's line height multiplier  
    const totalHeight \= (fontSize \* 1.25) \* lines.length;

    // 5\. Apply padding, add a 5% safety buffer, and round up  
    const reqWidth \= Math.ceil((maxWidth \+ (12 \* 2)) \* 1.05);  
    const reqHeight \= Math.ceil((totalHeight \+ (12 \* 2)) \* 1.05);

    return { reqWidth, reqHeight };  
}

## **3\. The Tool Schema (Function Declaration)**

You need to register this tool with the Gemini API so the agent knows it can calculate dimensions.

{  
  "name": "calculate\_excalidraw\_bounds",  
  "description": "Calculates the exact pixel width and height required for a text block or its parent container in Excalidraw.",  
  "parameters": {  
    "type": "object",  
    "properties": {  
      "text": {  
        "type": "string",  
        "description": "The exact text to be rendered. Use \\\\n for line breaks."  
      },  
      "font\_family": {  
        "type": "integer",  
        "description": "Excalidraw font code: 1 (Virgil), 2 (Helvetica), or 3 (Cascadia)."  
      },  
      "font\_size": {  
        "type": "integer",  
        "description": "The font size in pixels. Standard defaults are usually 16 or 20."  
      }  
    },  
    "required": \["text", "font\_family", "font\_size"\]  
  }  
}

## **4\. System Prompt Updates**

The AI must be strictly instructed to stop guessing dimensions and rely on the tool. Append the following to the agent's system prompt:

CRITICAL INSTRUCTION FOR DIAGRAM DIMENSIONS:  
You are prohibited from guessing the \`width\` or \`height\` of any text element or any shape (rectangle, ellipse, diamond) that contains text. 

Before generating the final JSON:  
1\. Determine the exact text content (including \\n line breaks), font family (1, 2, or 3), and font size.  
2\. Call the \`calculate\_excalidraw\_bounds\` tool with these exact parameters.  
3\. Use the returned \`reqWidth\` and \`reqHeight\` integers EXACTLY as the \`width\` and \`height\` values for BOTH the text element and its parent container shape.   
4\. Never allow text width to exceed its container width.

## **5\. Execution Plan for the AI Agent reading this:**

1. Implement the calculate\_excalidraw\_bounds utility function in the codebase.  
2. Bind the function to the Gemini API tool definitions.  
3. Update the conductor/agent's System Prompt to include the instructions above.  
4. Test a generation containing a long, multi-line string in a monospace font (family 3\) to ensure the bounding box correctly encompasses the text.
