def get_reply(user_input):
    """Return a predefined reply based on the user's message."""
    message = user_input.strip().lower()

    if message == "hello":
        return "Hi!"
    elif message == "how are you":
        return "I'm fine, thanks!"
    elif message == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I don't understand that."


def main():
    print("Chatbot: Say 'hello', 'how are you', or 'bye'.")

    while True:
        user_input = input("You: ")
        reply = get_reply(user_input)
        print("Chatbot:", reply)

        if user_input.strip().lower() == "bye":
            break


main()