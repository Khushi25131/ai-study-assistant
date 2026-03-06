from flask import Flask, request, jsonify
from transformers import pipeline

app = Flask(__name__)

# Load AI model
generator = pipeline("text-generation", model="gpt2")

@app.route('/')
def home():
    return "AI Study Assistant is Running!"

@app.route('/summarize', methods=['POST'])
def summarize_text():
    data = request.json
    text = data.get("text")

    if not text:
        return jsonify({"error": "No text provided"}), 400

    prompt = f"Summarize this text in a short way:\n{text}"

    result = generator(prompt, max_length=80, num_return_sequences=1)

    return jsonify({
        "original_text": text,
        "summary": result[0]["generated_text"]
    })

if __name__ == "__main__":
    app.run(debug=True)