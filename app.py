from flask import Flask, render_template, request
from textblob import TextBlob
import nltk

# Ensure punkt is downloaded for sentence tokenization
nltk.download('punkt')

app = Flask(__name__)

def summarize_text(text, sentence_count=2):
    blob = TextBlob(text)
    sentences = blob.sentences
    if len(sentences) <= sentence_count:
        return text
    # Pick first few sentences for simple summarization
    summary = " ".join(str(sent) for sent in sentences[:sentence_count])
    return summary

@app.route("/", methods=["GET", "POST"])
def index():
    summary = ""
    original_text = ""
    if request.method == "POST":
        original_text = request.form["text"]
        if original_text.strip():
            summary = summarize_text(original_text, sentence_count=3)
    return render_template("index.html", summary=summary, text=original_text)

if __name__ == "__main__":
    app.run(debug=True)
