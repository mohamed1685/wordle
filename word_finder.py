import random

def pick_randomly(filename):
    with open(filename, "r") as file:
        words = file.read().splitlines()  # Removes the \n
    return random.choice(words)

