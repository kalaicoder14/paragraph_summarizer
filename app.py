from flask import Flask, render_template, request
from groq import Groq
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Groq API setup
api_key = os.getenv("GROQ_API_KEY")
client = Groq(api_key=api_key)

@app.route("/", methods=["GET", "POST"])
def home():
    paragraph = ""
    summary = ""

    if request.method == "POST":
        paragraph = request.form.get("paragraph", "")

        if paragraph.strip():
            prompt = f"""
            Read the following paragraph carefully and summarize it in one concise sentence:

            {paragraph}
            """

            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=100
            )

            summary = response.choices[0].message.content

    return render_template(
        "index.html",
        paragraph=paragraph,
        summary=summary
    )

if __name__ == "__main__":
    app.run(debug=True)
