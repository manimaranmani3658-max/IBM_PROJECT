
from flask import Flask, render_template, request, jsonify
from openai import OpenAI
import os

app = Flask(__name__)

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():

    question = request.json.get("question", "").strip()

    if not question:
        return jsonify({"answer": "Enter a question!"}), 400

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": "You are a Cloud Computing and Virtualization AI Assistant. Explain concepts in detail with examples, headings and simple language."
                },
                {
                    "role": "user",
                    "content": question
                }
            ],
            max_tokens=1500
        )

        answer = response.choices[0].message.content

    except Exception as e:
        print("Error:", e)
        answer = "Unable to generate answer. Check API key and internet."

    return jsonify({"answer": answer})

if __name__ == "__main__":
    app.run(debug=True)
