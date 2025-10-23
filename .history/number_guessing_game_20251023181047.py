import random

answer = input("Hello! Wanna play a game? (Y/N)\n")
if answer.lower() != "y":
    quit()

tries = 0
number = random.randrange(1, 1000, 1)
print("Guess a number in range 1-1000 I generated!")

while True:
    guess = input()

    if guess.isdigit():
        tries +=1

        if int(guess) > number:
            print("Sorry! Small tip: your guess is too high, try a lower one!")
        if int(guess) < number:
            print("Sorry! Small tip: your guess is too low, try a higher one!")
        if int(guess) == number:
            break
        
    else:
        print("You are only allowed to give me numbers!")
    

print("Wow! You got the right number and you only needed", tries, "tries...")

