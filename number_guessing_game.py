import random

number = random.randint(1, 100)
attempts = 0
max_attempts = 5

print("WELCOME TO THE NUMBER GUESSING GAME")
print("Guess the Number Between 1 and 100")

while attempts < max_attempts:

    guess = int(input("ENTER YOUR GUESSED NUMBER: "))
    attempts += 1

    if guess > number:
        print("Guess is too high! Try Again")

    elif guess < number:
        print("Guess is too low! Try Again")

    else:
        print("CONGRATULATIONS! Correct Guess")
        print("You guessed it in", attempts, "attempts")
        break

    print("Number of attempts left:", max_attempts - attempts)

else:
    print("GAME OVER! TRY AGAIN")
    print("Correct Number was:", number)
print("THANKS FOR PLAYING")
