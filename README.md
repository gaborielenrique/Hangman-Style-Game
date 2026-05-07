Overview

A terminal-based Hangman-inspired word guessing game built in Python. The player can either guess individual letters or attempt to guess the full word at any time. Words are organized into categories, and each game randomly selects both a category and a word. This project was built to practice:
- Python fundamentals
- Game loop design
- Input validation
- Terminal rendering
- Data organization using dictionaries and lists
- General problem solving


Features

- Randomly selected categories and words
- Ability to guess:
  - Single letters
  - Entire words
- Tracks:
  - Correct guesses
  - Incorrect guesses
  - Remaining attempts
- Input validation for invalid entries
- Replay system
- Terminal screen refreshing for a cleaner UI
- Multiple categories including:
  - Animals
  - Countries
  - Movies
  - Foods
  - Sports
  - Colors
  - Professions
  - And more


Technologies Used

- Python
- Standard library modules:
  - random
  - os
  - time
No external libraries are required


How It Works

1. The game randomly selects:
  - A category
  - A word from that category
2. The player chooses whether to:
  - Guess a letter
  - Guess the full word
3. The game:
  - Reveals correctly guessed letters
  - Tracks incorrect guesses
  - Ends when:
    - The player guesses the word
    - The player runs out of attempts


Example Gameplay

Word: _ _ _ a _
Hint: animals
Letters guessed right : a
Letters guessed wrong: x, z
Attempts left: 4


Project Structure

Hangman-Style-Game/
|
|--main.py
|__README.md


What I learned
- Structuring medium-sized Python scripts
- Managing game state
- Building reusable helper functions
- Handling edge cases and invalid input
- Improving terminal-based user experience


Future Improvements
- Add difficulty levels
- Add ASCII hangman graphics
- Add score tracking
- Save high scores to a file or a database
