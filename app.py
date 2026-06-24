from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Basic mental health response logic
def get_response(user_text):
    user_text = user_text.lower()
    
    responses = {
        "hi": "Hello! I'm here to listen. How are you feeling today?",
        "sad": "I'm sorry you're feeling this way. Would you like to talk about what's bothering you?",
        "anxious": "When you feel anxious, try taking deep breaths. I'm right here with you.",
        "tired": "It sounds like you've had a long day. Remember to be kind to yourself.",
        "help": "If you're in immediate danger, please contact a local crisis hotline or emergency services."
    }

    # Search for keywords in the user's message
    for word in responses:
        if word in user_text:
            return responses[word]
            
    return "I hear you. Tell me more about that."

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chat():
    msg = request.form["msg"]
    return jsonify({"response": get_response(msg)})

if __name__ == "__main__":
    app.run(debug=True)