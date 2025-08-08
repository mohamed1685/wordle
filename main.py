from word_finder import pick_randomly
from word_exists_function import word_exists
guesses = 0

word = pick_randomly("words.txt")
grid = ['' for i in range(6)]
while True:
    if guesses == 6:
        break
    guess = input()
    if word_exists(guess, "words.txt"):
        grid[guesses] = guess
        guesses += 1
    else:
        print("The word doesnt exist")
    for i in grid:
        print(i)
