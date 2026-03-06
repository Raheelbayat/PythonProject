import random
# TODO-1: Update code to use words_list from hangman_words
from hangman_words import words_list
from hangman_arts import stages
from hangman_arts import logo

# TODO-3: Import the logo from hangman_arts and print it at the start of the game
print(logo)

lives = 6

chosen_word = random.choice(words_list).lower()

placeholder = ""
word_length = len(chosen_word)
for position in range(word_length):
    placeholder += "_"

print(placeholder)

game_over = False
correct_letters = []
while not game_over:
    # TODO-6: Update the code below to tell the user how many lives they have left.
    guess = input("Guess a letter: ").lower()
    # TODO-4: If the user has entered a letter they've already guessed, print the letter and let them know!

    display = ""
    for letter in chosen_word:
        if letter == guess:
            display += letter
            correct_letters.append(letter)
        elif letter in correct_letters:
            display += letter
        else:
            display += "_"

    print(display)
    # TODO-5: If the letter is not in the chosen_word, print out the letter and let the user know.

    if guess not in chosen_word:
        lives -= 1
        print(f"You guessed {guess}, that is not in the word. You lost a life!")
        if lives == 0:
            game_over = True
            # TODO-7: Update the print statement to give the user the correct word they were trying to guess.
            print({guess}, "You Lose!")

    if "_" not in display:
        game_over = True

    # TODO-2: Update the code to use the stages from hangman_arts
    print(stages[-lives-1])