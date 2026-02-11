from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def get_bot_response(user_input):
    user_input = user_input.lower()

    responses = {
        "hello": "Hi there! How can I help you?",
        "hi": "Hello! I'm your chatbot friend 😊",
        "how are you": "I'm doing great! What about you?",
        "your name": "I'm your friendly chatbot!",
        "bye": "Goodbye! Have a nice day!"
    }

    for key in responses:
        if key in user_input:
            return responses[key]

    return "I'm not sure I understand. Could you say that differently?"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def get_bot_reply():
    user_text = request.form["msg"]
    bot_reply = get_bot_response(user_text)
    return jsonify({"response": bot_reply})

if __name__ == "__main__":
    app.run(debug=True)
