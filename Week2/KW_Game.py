secret_word = "pizza"
guessed_letters = []
number_of_guesses = 10

print("Welcome to hangman (but imagine it's a less morbid name)")
print("You have " + str(number_of_guesses) + " tries to guess the word :)")
print("The word has " + str(len(secret_word)) + " letters")

while True:
    if number_of_guesses == 0:
        print("Sorry, you lose :(")
        break

    guessed_letter = input("Guess a letter: ")
    guessed_letters.append(guessed_letter)
    number_of_guesses -= 1

    if(guessed_letter in secret_word):
        print("You guessed a letter!")
    else:
        print("That letter is not in the word :(")

    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter
        else:
            display_word += "_"
    print(display_word)
    print("You have guessed: " + str(number_of_guesses) + " guesses left")

    if(display_word == secret_word):
        print("You win! The word was " + secret_word)
        break
