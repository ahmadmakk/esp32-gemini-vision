import os
from flask import Flask, request
import google.generativeai as genai

app = Flask(__name__)

genai.configure(api_key=os.environ["GEMINI_API_KEY"])
model = genai.GenerativeModel("gemini-1.5-flash")

@app.route("/analyze", methods=["POST"])
def analyze():
    img = request.data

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

@app.route("/")
def home():
    return "ESP32 vision server running"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
