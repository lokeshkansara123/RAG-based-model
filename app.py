from flask import Flask, render_template, request, jsonify
from process_incoming import ask_question

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()
        user_msg = data.get("message")

        if not user_msg:
            return jsonify({"reply": "Please ask a valid question."})

        reply = ask_question(user_msg)

        return jsonify({"reply": reply})

    except Exception as e:
        print("ERROR:", e)
        return jsonify({"reply": "⚠️ Server error. Check backend logs."})


if __name__ == "__main__":
    app.run(debug=True)
