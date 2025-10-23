import random

answer = input("Hello! Wanna play a game? (Y/N)/n")
if answer.lower() != "y":
    quit()

tries = 0
number = random.randrange(1, 1000, 1)
print("Guess a number in range 1-1000 I generated!")
print(number)
