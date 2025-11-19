import art, random

print(art.logo)

print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")
difficulty = input("Choose a difficulty. Type 'easy' or 'hard': ")

if difficulty == "hard":
    attempts = 5
elif difficulty == "easy":
    attempts = 10

number = random.randint(1, 100)

while attempts > 0:
    print(f"You have {attempts} attempts remaining to guess the number.")
    guess = int(input("Make a guess: "))
    if guess > number:
        print("Too high.")
    elif guess < number:
        print("Too low.")
    else:
        print(f"You got it! The answer was {number}.")
        break
    print("Guess again.")
    attempts -= 1

if attempts == 0:
    print("You've run out of guesses. Refresh the page to run again.")