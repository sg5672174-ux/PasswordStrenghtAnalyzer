from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)

def analyze_password(password):
    score = 0
    suggestions = []

    if len(password) >= 8:
        score += 20
    else:
        suggestions.append("Password should be at least 8 characters long")

    if len(password) >= 12:
        score += 10

    if re.search(r'[A-Z]', password):
        score += 15
    else:
        suggestions.append("Add at least one uppercase letter")

    if re.search(r'[a-z]', password):
        score += 15
    else:
        suggestions.append("Add at least one lowercase letter")

    if re.search(r'\d', password):
        score += 15
    else:
        suggestions.append("Add at least one number")

    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        score += 15
    else:
        suggestions.append("Add at least one special character")

    if len(password) >= 16:
        score += 10

    if score < 30:
        strength = "Very Weak"
    elif score < 50:
        strength = "Weak"
    elif score < 70:
        strength = "Medium"
    elif score < 90:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return {
        "score": score,
        "strength": strength,
        "suggestions": suggestions
    }

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/check", methods=["POST"])
def check():
    password = request.json["password"]
    return jsonify(analyze_password(password))

if __name__ == "__main__":
    app.run(debug=True)