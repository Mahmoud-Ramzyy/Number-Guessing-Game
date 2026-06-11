# Number Guessing Game

A command-line Number Guessing Game built with Python as part of the roadmap.sh Number Guessing Game project.

The game generates a random number between 1 and 100, and the player must guess it within a limited number of attempts based on the selected difficulty level.

## Features

* Generate a random number between 1 and 100
* Three difficulty levels:

  * Easy (10 attempts)
  * Medium (5 attempts)
  * Hard (3 attempts)
* Feedback after each guess:

  * Too high
  * Too low
  * Correct guess
* Tracks the number of attempts used
* Measures and displays the time taken to guess the correct number
* Input validation
* Option to play multiple rounds

## Requirements

* Python 3.8 or higher

## Running the Game

```bash
python main.py
```

## Example

```text
Welcome to the Number Guessing Game!

Please select the difficulty level:
1. Easy (10 chances)
2. Medium (5 chances)
3. Hard (3 chances)

Enter your choice: 2

I'm thinking of a number between 1 and 100.

Enter your guess: 50
It's lower than that.

Enter your guess: 25
It's higher than that.

Enter your guess: 37
Congratulations! You guessed the correct number in 3 attempts.
Time taken: 18.42 seconds
```

## Learning Objectives

This project demonstrates:

* Python fundamentals
* Random number generation
* Conditional statements
* Loops
* User input handling
* Functions
* Time measurement using Python's standard library
* Basic game logic

## Project URL

https://roadmap.sh/projects/number-guessing-game
