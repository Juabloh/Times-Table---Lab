#
# Ask the user to enter a number to guess a randomly generated number by the computer
# I have provided you with the base code for this exercise.
# Your task is to allow the user multiple attempts using either of the following options:
#   1. Allow the user to have four guesses; let them know at the end if they have guessed the number or not and if they have,
#      display a message letting them know how many guesses it took them
#   2. Allow the user to keep guessing until they get it right; keep track of how many guesses it took them and display that to them.
#

import random

randomNumber = random.randint(1,100)
#print(randomNumber)
myNumber = int(input("Guess a number between 1 and 100 inclusive: "))
if(myNumber == randomNumber): # It took only one guess
    guessFlag = True
    print("Great! You guessed at the first time.")
else:
    if(myNumber > randomNumber):
        print("Go lower.")
    else:
        print("Go higher.")

    print("Sorry, you loose! The number is: " + str(randomNumber))
