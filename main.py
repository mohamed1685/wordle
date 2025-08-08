from word_finder import pick_randomly
from word_exists_function import word_exists
guesses = 0
colour_code = 37
word = pick_randomly("words.txt")
grid = ['' for i in range(6)]
while True:
    print()
    if guesses == 6:
        break
    guess = input()
    if word_exists(guess, "words.txt"):
        grid[guesses] = guess
        guesses += 1
    else:
        print("The word doesnt exist")
    for i in range(guesses):
        for j in range(5):
            if grid[i][j] in word:
                if grid[i][j] == word[j]:
                    print(f"\033[32m{grid[i][j]}\033[0m", end = "")
                else:
                    print(f"\033[33m{grid[i][j]}\033[0m", end = "")
            else:
                print(grid[i][j], end = "")
        print()

            
