"""
Basic Chatbot
A simple rule-based chatbot that responds to basic greetings.
"""

responses = {
    "hello": "Hello! How are you?",
    "hi": "Hi! How are you?",
    "good morning": "Good morning! How are you today?",
    "good evening": "Good evening! How are you this evening?",
    "how are you": "I'm fine, thanks!",
    "what's up": "I am here to chat with you.",
    "what is your name": "I am a simple chatbot.",
    "who are you": "I am a rule-based chatbot.",
    "how old are you": "I don't have an age, I'm just a program.",
    "bye": "Goodbye! Have a nice day.",
    "thanks": "You're welcome!",
    "thank you": "No problem!"
}


def get_response(user_input):
    """Return a response based on the user input."""
    normalized = user_input.lower().strip()

    if normalized in responses:
        return responses[normalized]

    if "good" in normalized and "bye" in normalized:
        return "Goodbye! Stay safe."
    if normalized.endswith("?"):
        return "That's an interesting question!"
    return "Sorry, I don't understand."


def main():
    print("\nWelcome to the Basic Chatbot!")
    print("Type 'quit' or 'bye' to exit.\n")

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue

        if user_input.lower() in ["quit", "exit", "bye"]:
            print("Chatbot: Goodbye! Have a nice day.")
            break

        response = get_response(user_input)
        print(f"Chatbot: {response}")


if __name__ == "__main__":
    main()
