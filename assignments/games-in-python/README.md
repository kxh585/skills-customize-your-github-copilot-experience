# 📘 Assignment: Hangman Game

## 🎯 Objective

Build a playable Hangman game in Python. Practice using strings, loops, conditionals, random selection, and user input to manage a complete game.

## 📝 Tasks

### 🛠️ Select a Word and Set Up the Game

#### Description
Create the data and game state needed to start a round of Hangman. Choose a secret word at random from a predefined list and prepare to track the player's progress and remaining attempts.

#### Requirements
Completed program should:

- Select one secret word at random from a predefined list.
- Track the letters the player has guessed.
- Set and track a limited number of incorrect guesses.


### 🛠️ Play and Finish a Round

#### Description
Repeatedly ask the player to guess a letter, show the current state of the word, and update the game based on each guess. Finish the round when the word is guessed or the player runs out of attempts.

#### Requirements
Completed program should:

- Accept a letter guess from the player.
- Display the word with guessed letters revealed and unguessed letters hidden (for example, `_ _ _ _`).
- Decrease the remaining attempts for an incorrect guess and show how many remain.
- End when the player guesses the word or has no attempts left.
- Display a clear win or lose message.
