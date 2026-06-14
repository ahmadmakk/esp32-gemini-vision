import os
from flask import Flask, request
import google.generativeai as genai

app = Flask(__name__)

# Ensure your GEMINI_API_KEY is in Render Environment Variables
genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))
# OLD:
# model = genai.GenerativeModel("gemini-1.5-flash")

# NEW (Try this first):
model = genai.GenerativeModel("gemini-3.5-flash")

@app.route("/analyze", methods=["POST"])
def analyze():
    try:
        img_data = request.data
        if not img_data or len(img_data) == 0:
            return "Empty image", 400
            
        prompt = "Analyze the image. Return ONLY one letter: A, B, C, D, or E."
        
        response = model.generate_content([
            prompt,
            {"mime_type": "image/jpeg", "data": img_data}
        ])
        
        # Return plain text and strip whitespace
        return response.text.strip(), 200
        
    except Exception as e:
        print(f"Server Error: {str(e)}")
        return str(e), 500

@app.route("/")
def home():
    return "ESP32 vision server running"

if __name__ == "__main__":
    app.run()
