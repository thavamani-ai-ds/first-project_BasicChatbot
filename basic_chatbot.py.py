print("================================")
print("       WELCOME TO CHATBOT")
print("================================")

print("Type hello, hi, how are you, name, help or bye")

while True:

    user = input("You: ").strip().lower()

    if user == "hello" or user == "hi":
        print("Bot: Hello! Welcome!")

    elif user == "how are you":
        print("Bot: I am fine. Thank you!")

    elif user == "what is your name":
        print("Bot: I am a Python chatbot.")

    elif user == "help":
        print("Bot: You can say hello, ask my name or say bye.")

    elif user == "bye":
        print("Bot: Goodbye! Have a nice day!")
        break

    else:
        print("Bot: Sorry, I don't understand your message.")

print("Chatbot closed successfully!")
