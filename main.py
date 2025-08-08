from word_finder import pick_randomly
from word_exists_function import word_exists
guesses = 0
guess = input("take a guess: ")
word = pick_randomly("words.txt")
if word_exists(guess, "words.txt"):
    print("The word exists")
else:
    print("The word doesnt exist")
