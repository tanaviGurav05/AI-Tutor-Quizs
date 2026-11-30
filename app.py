import os
from flask import Flask, render_template, request
from dotenv import load_dotenv
from google import genai

# Load environment variables from .env
load_dotenv()

# Create Gemini client (NEW SDK STYLE)
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    topic = request.form.get("topic")
    difficulty = request.form.get("difficulty")

    prompt = f"""
You are an AI Tutor.

Topic: {topic}
Difficulty: {difficulty}

Generate:
1) 5 MCQs with options A, B, C, D
2) Correct answer for each
3) Explanation for each
4) Learning recommendation at the end
"""

    # Generate content using Gemini (NEW CLIENT API)
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    quiz = response.text

    return render_template(
        "index.html",
        quiz=quiz,
        topic=topic,
        difficulty=difficulty
    )

if __name__ == "__main__":
    app.run(debug=True)