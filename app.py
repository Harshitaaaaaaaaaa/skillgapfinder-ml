from flask import Flask, request, jsonify
from ml.tfidf import calculate_similarity

app = Flask(__name__)

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.json or {}
    resume = data.get("resumeText", "")
    jd = data.get("jobDescription", "")

    score = calculate_similarity(resume, jd)

    return jsonify({
        "matchPercentage": score
    })

if __name__ == "__main__":
    app.run()
