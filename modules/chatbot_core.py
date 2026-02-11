import random
import sympy as sp

def get_bot_response(user_input):
    user_input = user_input.lower().strip()

    # --- Study Material Section ---
    if "study" in user_input or "material" in user_input:
        return "Here are some topics: Python, Data Structures, AI, Web Dev, and Machine Learning."

    # --- Math Section ---
    if "calculate" in user_input or "solve" in user_input:
        try:
            expr = user_input.replace("calculate", "").replace("solve", "")
            result = sp.sympify(expr).evalf()
            return f"The result is {result}"
        except Exception:
            return "Sorry, I couldn't solve that equation."

    # --- General Replies ---
    responses = {
        "hello": "Hi there! How can I help you today?",
        "hi": "Hello! I'm your friendly study chatbot.",
        "how are you": "I'm doing great! What about you?",
        "who are you": "I'm your study and language assistant chatbot.",
        "bye": "Goodbye! Have a nice day!",
        "math": "I can solve equations and perform calculations!"
    }

    for key in responses:
        if key in user_input:
            return responses[key]

    # --- Fallback ---
    return random.choice([
        "I'm not sure, can you explain more?",
        "Interesting! Tell me more about that.",
        "Let's learn something new today!",
        "Try asking me about study topics or math problems."
    ])
