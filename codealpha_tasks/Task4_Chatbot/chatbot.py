print("AI Chatbot Started 🤖")

responses = {
    "hello": "Hi! How can I help you?",
    "hi": "Hello! कैसे मदद कर सकता हूँ?",
    "how are you": "I am fine 😊",
    "your name": "I am CodeAlpha Chatbot",
    "bye": "Goodbye! Have a nice day 👋"
}

while True:
    user = input("You: ").lower()

    if user in responses:
        print("Bot:", responses[user])
    else:
        print("Bot: I am still learning this response 🤖")

    if user == "bye":
        break