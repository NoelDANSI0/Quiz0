from pathlib import Path
from flask import Flask, request, render_template

BASE_DIR = Path(__file__).resolve().parent
app = Flask(__name__, template_folder=str(BASE_DIR))

with (BASE_DIR / "index.html").open("r", encoding="utf-8") as f:
    html_content = f.read()

@app.route("/")
def quiz():
    return html_content

@app.route("/resultat", methods=["POST"])
def resultat():

    score = 0
    if request.form.get("q1") == "Paris":
        score += 1
    if request.form.get("q2") == "15":
        score += 1
    if request.form.get("q3") == "Bleu":
        score += 1
    if request.form.get("q4") == "48":
        score += 1
    if request.form.get("q5") == "Madrid":
        score += 1

    return render_template("resultat.html", score=score)

if __name__ == "__main__":
    app.run(debug=True)
