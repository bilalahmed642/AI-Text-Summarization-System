from flask import Flask, request, jsonify
from flask_cors import CORS

from src.summarize import generate_summary
from src.preprocess import clean_text

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "AI Text Summarization API is running"

@app.route("/summarize", methods=["POST"])
def summarize_text():

    data = request.get_json()
    text = data.get("text", "")

    if text == "":
        return jsonify({"error": "No text provided"})

    # preprocess
    cleaned_text = clean_text(text)

    # generate summary
    summary = generate_summary(cleaned_text)

    return jsonify({
        "original_text": text,
        "summary": summary
    })

if __name__ == "__main__":
    app.run(debug=True)