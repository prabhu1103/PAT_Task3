# 1.Guess the Number

import random

number = random.randint(1, 100)
attepts = 0

print ("Welcome to the Guess the Number Game!")

while True:
    guess = int(input("Enter your guess: "))
    attepts += 1
    
    if guess < number:
        print("Too low! Try again.")
    elif guess > number:
        print("Too high! Try again.")
    else:
        print(f"Congratulations! You've guessed the number {number} in {attepts} attempts.")
        break

# ------------------------------------------------------
# 2.Word Scramble

import random
words = ['python', 'javascript', 'java', 'automation', 'pytest', 'guvi', 'selenium']
random_word = random.choice(words)
scrambled_word = ''.join(random.sample(random_word, len(random_word)))
print(scrambled_word)
attempts=0

while True:
    guess = input("Enter your guess: ")
    attempts = attempts+1

    if guess != random_word:
        print("Please try again")
    else:
        print(f"Congrats, You got the correct word {random_word} in {attempts} attempts")
        break