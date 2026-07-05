✅ TASK 4: Basic Chatbot
Goal: Build a simple rule-based chatbot.
Basic ChatBot

CodeAlpha Python Programming Internship - Task 4

Project Overview

Basic ChatBot is a simple rule-based chatbot developed using Python. The chatbot interacts with users by responding to predefined messages such as greetings, questions, and exit commands.

This project demonstrates the fundamentals of chatbot development using conditional statements, loops, functions, and user input handling.

---

Features

- Interactive text-based conversation
- Responds to predefined user inputs
- Continuous conversation using loops
- Graceful exit command
- Beginner-friendly implementation
- Easy to customize with new responses

---

Technologies Used

- Python 3
- Functions
- Loops
- Conditional Statements (if-elif-else)
- Input and Output Operations

---

Project Structure

Basic-ChatBot/
│
├── chatbot.py
├── README.md
└── screenshots/
    └── chatbot_demo.png

---

Source Code

def chatbot():
    print("=" * 50)
    print("      Welcome to Basic ChatBot")
    print("      Type 'bye' to exit")
    print("=" * 50)

    while True:
        user_input = input("\nYou: ").lower().strip()

        if user_input == "hello":
            print("Bot: Hi! Nice to meet you.")

        elif user_input == "how are you":
            print("Bot: I'm fine, thanks for asking!")

        elif user_input == "what is your name":
            print("Bot: My name is Basic ChatBot.")

        elif user_input == "who created you":
            print("Bot: I was created using Python.")

        elif user_input == "bye":
            print("Bot: Goodbye! Have a great day.")
            break

        else:
            print("Bot: Sorry, I don't understand that.")

# Run chatbot
chatbot()

---

How It Works

1. The chatbot greets the user.
2. It waits for user input.
3. It checks the input using if-elif conditions.
4. It returns a predefined response.
5. The conversation continues until the user types "bye".

---

Supported Commands

User Input| Bot Response
hello| Hi! Nice to meet you.
how are you| I'm fine, thanks for asking!
what is your name| My name is Basic ChatBot.
who created you| I was created using Python.
bye| Goodbye! Have a great day.

---

How to Run

Step 1

Install Python 3.

Step 2

Save the code as:

chatbot.py

Step 3

Run the program:

python chatbot.py

---

Sample Conversation

You: hello
Bot: Hi! Nice to meet you.

You: how are you
Bot: I'm fine, thanks for asking!

You: bye
Bot: Goodbye! Have a great day.

---

Concepts Demonstrated

- Functions
- Loops
- Conditional Statements
- User Input Handling
- Rule-Based Chatbot Logic

---

Future Enhancements

- Add more responses
- Support multiple greetings
- Add date and time functionality
- Integrate speech recognition
- Build a GUI version using Tkinter

---

Learning Outcome

This project helps learners understand the fundamentals of chatbot development and how user interactions can be handled using Python programming constructs.

---

Author

Shaik Sameera Nighar

CodeAlpha Python Programming Internship