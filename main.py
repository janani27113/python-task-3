#python program to build number guessing game using while loop.

#import random module
import random

secret_number = random.randint(1,100)
guess = 0
attempts = 0

print("Guess the number between 1 and 100")

#while loop
while secret_number != guess:
    guess = int(input("Enter your guess: "))
    attempts = attempts + 1

    if guess > secret_number:
        print("Too High")
    elif guess < secret_number:
        print("Too Low")
    else:
        print(f"Correct! you guessed the number in {attempts} attempts")


#python program to build unscramble game

#import random module
import random

words = ["python ", "javascript", "java", "automation", "pytest", "guvi", "selenium"]

#while loop
while True:
    word = random.choice(words)

#string manupulation
    jumbled_word = list(word)
    random.shuffle(jumbled_word)

    jumbled_word = ''.join(jumbled_word)

    print("Jumbled input :", jumbled_word)

    guess = input("Player guess: ")
#conditions
    if guess == word:
        print("Correct!")
    else:
        print("Incorrect!")
