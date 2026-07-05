✅ TASK 1: Hangman Game
Goal: Create a simple text-based Hangman game where the player guesses a word one letter at a time.

Hangman Game

CodeAlpha Python Programming Internship - Task 1

Project Overview

Hangman Game is a simple text-based word guessing game developed using Python. The player attempts to guess a randomly selected word one letter at a time. The game provides a limited number of incorrect guesses before ending.

This project demonstrates the use of Python fundamentals including loops, conditional statements, strings, and random word selection.

---

Features

- Random word selection from a predefined list
- Letter-by-letter word guessing
- Maximum of 6 incorrect attempts
- Displays current word progress
- Prevents repeated guesses
- Win and lose conditions
- Console-based gameplay

---

Technologies Used

- Python 3
- Random Module
- While Loop
- If-Else Statements
- Strings
- Lists
- Input/Output Operations

---

Project Structure

Hangman-Game/
│
├── hangman.py
├── README.md
└── screenshots/
    └── game_demo.png

---

Source Code

import random

words = ["python", "coding", "laptop", "career", "intern"]

word = random.choice(words)

guessed_letters = []
incorrect_guesses = 0
max_attempts = 6

print("=" * 50)
print("        Welcome to Hangman Game")
print("=" * 50)

while incorrect_guesses < max_attempts:

    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    if "_" not in display_word:
        print("\nCongratulations! You guessed the word:", word)
        break

    guess = input("Enter a letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed that letter.")

    elif guess in word:
        guessed_letters.append(guess)
        print("Correct Guess!")

    else:
        guessed_letters.append(guess)
        incorrect_guesses += 1
        print("Wrong Guess!")
        print(f"Remaining Attempts: {max_attempts - incorrect_guesses}")

else:
    print("\nGame Over!")
    print("The correct word was:", word)

---

How It Works

1. The program selects a random word from a predefined list.
2. The player guesses one letter at a time.
3. Correct letters are revealed in the word.
4. Incorrect guesses reduce the remaining attempts.
5. The player wins by guessing all letters before attempts run out.
6. The game ends after 6 incorrect guesses.

---

How to Run

Step 1

Install Python 3.

Step 2

Save the code as:

hangman.py

Step 3

Run the program:

python hangman.py

---

Sample Output

==================================================
        Welcome to Hangman Game
==================================================

Word: _ _ _ _ _ _

Enter a letter: p
Correct Guess!

Word: p _ _ _ _ _

Enter a letter: x
Wrong Guess!
Remaining Attempts: 5

---

Concepts Demonstrated

- Random Module
- While Loops
- If-Else Conditions
- String Manipulation
- Lists
- User Input Handling

---

Future Enhancements

- Multiple difficulty levels
- Score tracking system
- Hint feature
- Graphical User Interface (GUI)
- Category-based word selection

---

Learning Outcome

This project helps learners understand how to use loops, conditions, strings, and randomization to create an interactive console-based game.

---

Author

Shaik Sameera Nighar

CodeAlpha Python Programming Internship