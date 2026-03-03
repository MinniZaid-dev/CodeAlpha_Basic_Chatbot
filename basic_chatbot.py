print("=" * 40)
print("        SIMPLE CHATBOT 🤖")
print("=" * 40)
print("Type 'bye' to exit\n")

while True:
    user = input("You: ").lower().strip()

    if user == "hello" or user == "hi":
        print("Bot: Hello! Nice to meet you 😊")

    elif user == "how are you":
        print("Bot: I'm doing great! How about you?")

    elif user == "what is your name":
        print("Bot: I'm a Rule-Based Python Chatbot.")

    elif user == "who created you":
        print("Bot: I was created as part of a Python internship project.")

    elif user == "what is python":
        print("Bot: Python is a powerful and beginner-friendly programming language.")

    elif user == "what is ai":
        print("Bot: AI stands for Artificial Intelligence.")

    elif user == "what is devops":
        print("Bot: DevOps combines development and IT operations.")

    elif user == "what is cloud computing":
        print("Bot: Cloud computing delivers services over the internet.")

    elif user == "tell me a joke":
        print("Bot: Why do programmers love dark mode? Because light attracts bugs!")

    elif user == "thanks" or user == "thank you":
        print("Bot: You're welcome!")

    elif user == "help":
        print("Bot: Try saying hello, ai, python, devops, joke, or bye.")

    elif user == "bye":
        print("Bot: Goodbye! Have a great day! 👋")
        break

    else:
        print("Bot: Sorry, I don't understand that.")