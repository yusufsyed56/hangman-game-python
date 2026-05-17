import random
from hangman_art import stages,logo
lives = 6
import hangman_words
chosen_word = random.choice(hangman_words.word_list)
print("WELCOME TO " + logo)
placeholder =("")
for i in range(len(chosen_word)):
    placeholder+="_"

print("Word to guess " + placeholder)

game_over = False
correct_letters =[]

while not game_over:
    print(f"****************************{lives}/6 LIVES LEFT***************************")
    guess = input("Guess a letter:").lower()

    if guess in correct_letters:
        print(f"You already guessed this letter {guess}")

    display=""

    for letter in chosen_word:
        if letter == guess:
            display+=letter
            correct_letters.append(guess)
        elif letter in correct_letters:
            display+= letter
        else:
            display+="_"

    print("Word to guess " + display)

    if guess not in chosen_word:
        lives-=1
        print(f"You guessed this letter {guess}, It is not in the word. You lose a life.")
        if lives == 0:
            game_over = True
            print(f"*************************IT WAS {chosen_word}! YOU LOSE*************************")


    if "_" not in display:
        game_over = True
        print("***************************YOU WIN*************************")
    print(stages[lives])