# Basic Rule-Based Chatbot

print("=== SIMPLE CHATBOT ===")
print("Chat with me! Type 'bye' to exit.")

while True:
    message = input("You: ").lower().strip()

    if message in ["hello", "hi", "hey"]:
        print("Bot: Hi! How can I help you?")
    elif "how are you" in message:
        print("Bot: I'm fine, thanks for asking!")
    elif "your name" in message:
        print("Bot: I am a simple Python chatbot.")
    elif "help" in message:
        print("Bot: I can respond to greetings, questions about my name, and 'how are you'.")
    elif message in ["bye", "goodbye", "exit"]:
        print("Bot: Goodbye!")
        break
    else:
        print("Bot: Sorry, I don't understand. Try saying 'hello' or 'help'.")