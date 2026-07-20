
def get_response(user_input):
    """Return a reply based on simple keyword rules."""
    
    text = user_input.lower().strip()

    if text in ("hello", "hi", "hey"):
        return "Hi there! 👋"
    elif "how are you" in text:
        return "I'm fine, thanks! How about you?"
    elif "your name" in text:
        return "I'm ChatBot, a simple Python program."
    elif "help" in text:
        return "You can say hello, ask how I am, or say bye to exit."
    elif "thank" in text:
        return "You're welcome! 😊"
    elif text in ("bye", "goodbye", "exit", "quit"):
        return "Goodbye! Have a great day! 👋"
    else:
        return "Sorry, I didn't understand that. Type 'help' for options."


def main():
    print("=" * 40)
    print("   Welcome to ChatBot! (type 'bye' to exit)")
    print("=" * 40 + "\n")

    while True:
        user_input = input("You: ")
        reply = get_response(user_input)
        print("Bot:", reply, "\n")

        
        if user_input.lower().strip() in ("bye", "goodbye", "exit", "quit"):
            break


if __name__ == "__main__":
    main()
