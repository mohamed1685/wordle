#this function takes as input a word and outputs a boolean value true if the word is in the words.txt file and false if it isnt
def word_exists(word, filename):
    with open(filename, "r") as file:
        words = file.read().splitlines()  
    return word in words


