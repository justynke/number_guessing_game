import random

answer = input("Hello! Wanna play a game? (Y/N)\n")
if answer.lower() != "y":
    quit()

tries = 0
number = random.randrange(1, 1000, 1)
print("Guess a number in range 1-1000 I generated!")
guess = int(input())

while (guess != number):
    tries +=1
    if guess > number:
        print("Sorry! Small tip: your guess is too high, try a lower one!")
    else:
        print("Sorry! Small tip: your guess is too low, try a higher one!")
    guess = int(input())

print("Wow! You got the right number and you only needed ", number, " tries...")

