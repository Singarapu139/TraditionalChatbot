print("Welcome to the Traditional Chatbot")

while True:
    user = input("You: ").lower()

    if user == "hello":
        print("Bot: Hello! Nice to meet you.")

    elif user == "help":
        print("Bot: Available commands are hello, help, course, bye")

    elif user == "course":
        print("Bot: This project is for Artificial Intelligence and HCI.")

    elif user == "bye":
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: Sorry, I do not understand.")