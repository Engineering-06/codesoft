def chatbot():
    print("Chatbot: Hello! I am a simple chatbot.")
    print("Type 'bye' to end the conversation.\n")

    while True:
        user_input = input("You: ").lower()

        if user_input in ["hello", "hi", "hey"]:
            print("Chatbot: Hello! How can I help you?")

        elif "how are you" in user_input:
            print("Chatbot: I'm fine, thank you! How about you?")

        elif "your name" in user_input:
            print("Chatbot: My name is ChatBot.")

        elif "help" in user_input:
            print("Chatbot: I can answer simple questions like greetings, name, and time.")

        elif "time" in user_input:
            from datetime import datetime
            current_time = datetime.now().strftime("%H:%M:%S")
            print(f"Chatbot: The current time is {current_time}")

        elif user_input in ["bye", "exit", "quit"]:
            print("Chatbot: Goodbye! Have a great day!")
            break

        else:
            print("Chatbot: Sorry, I don't understand that.")

# Run the chatbot
chatbot()