from flask import Flask, request, render_template
from backend.pdf_reader import extract_text
from backend.summarizer import summarize_text
import os

app = Flask(__name__)  # templates/ is at the root, Flask finds it automatically

@app.route("/", methods=["GET", "POST"])
def index():
    summary = ""
    if request.method == "POST":
        file = request.files["pdf"]
        file_path = os.path.join("temp.pdf")
        file.save(file_path)
        text = extract_text(file_path)
        summary = summarize_text(text)
    return render_template("index.html", summary=summary)

if __name__ == "__main__":
    app.run(debug=True)
