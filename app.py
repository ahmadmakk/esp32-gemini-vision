import os
from flask import Flask, request
import google.generativeai as genai

app = Flask(__name__)

# Configure API Key
genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-1.5-flash")

@app.route("/analyze", methods=["POST"])
def analyze():
    try:
        img = request.data
        if not img:
            return "No image received", 400

        prompt = """
        Return ONLY ONE LETTER:
        A = safe scene
        B = person detected
        C = obstacle nearby
        D = danger
        E = text/sign detected
        """

        response = model.generate_content([
            prompt,
            {"mime_type": "image/jpeg", "data": img}
        ])

        return response.text.strip()
    except Exception as e:
        # This will print the actual error to your Render Logs tab
        print(f"CRITICAL ERROR: {e}")
        return str(e), 500

@app.route("/")
def home():
    return "ESP32 vision server running"

if __name__ == "__main__":
    app.run()
