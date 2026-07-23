from flask import Flask, render_template, request
from resume_parser import extract_text
from ai import analyze_resume
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    file = request.files.get("resume")

    if not file or file.filename == "":
        return """
        <h2 style='text-align:center;color:red;margin-top:50px;'>
        ❌ Please select a PDF file.
        </h2>
        <center><a href="/">⬅ Back</a></center>
        """

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(filepath)

    # Resume Text
    text = extract_text(filepath)

    # Selected Role
    role = request.form.get("role")

    # AI Analysis
    result = analyze_resume(text, role)

    return f"""
<!DOCTYPE html>
<html lang="en">

<head>

<meta charset="UTF-8">

<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>AI Resume Analyzer</title>

<link rel="stylesheet" href="/static/style.css">

</head>

<body>

<div class="container">

<h1>🤖 AI Resume Analyzer</h1>

<p style="text-align:center;color:#666;margin-bottom:20px;">
Resume Analysis Completed Successfully
</p>

<div class="result">

<pre>{result}</pre>

</div>

<br>

<a href="/">

<button>

📄 Analyze Another Resume

</button>

</a>

<div class="footer">

<hr style="margin:25px 0;">

<p>

Developed by <b>Gururaj Hiremath</b>

</p>

</div>

</div>

</body>

</html>
"""

if __name__ == "__main__":
    app.run(debug=True)