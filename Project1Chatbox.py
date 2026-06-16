def chatbot():
    # Define rules in a dictionary: {input: response}
    responses = {
        "hi": "Hello! How are you?",
        "hello": "Hi there! How can I help you today?",
        "how are you?": "I'm doing great, thanks for asking!",
        "what is your name?": "I am a simple Python rule-based bot.",
        "help": "I can respond to greetings, ask me how I am, or type 'quit' to exit."
    }

    print("Chatbot: Hello! (Type 'quit' or 'exit' to stop)")

    while True:
        user_input = input("You: ").lower().strip()

        # Handle exit commands
        if user_input in ['quit', 'exit']:
            print("Chatbot: Goodbye!")
            break
        
        # Look up input in dictionary, default if not found
        response = responses.get(user_input, "I'm sorry, I don't understand that.")
        print(f"Chatbot: {response}")

# Run the bot
if __name__ == "__main__":
    chatbot()