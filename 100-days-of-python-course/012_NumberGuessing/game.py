import random

HARD_GUESSES = 5
EASY_GUESSES = 10


def generate_number():
    return random.randint(1, 100)

def get_guess_amount():
    difficulty = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()

    while difficulty not in ["easy", "hard"]:
        print(f"{difficulty} is not a valid choice.")
        difficulty = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()

    if difficulty == "hard":
        return HARD_GUESSES
    
    return EASY_GUESSES

def get_guess():
    while True:
        try:
            guess = int(input("Make a guess: ").strip())
            if guess < 1 or guess > 100:
                print("please choose a number between 1 and 100")
            else:
                return guess
        except ValueError:
            print("Please enter a valid integer.")


def game():
    print("Welcome to the number guessing game!")
    print("I'm thinking of a number between 1 and 100")
    num = generate_number()
    #print(f"Psst, the number is {num}")
    amount_guesses = get_guess_amount()

    while True:
        print()
        print(f"You have {amount_guesses} remaining to guess the number.")
        amount_guesses -= 1
        guess = get_guess()
        if guess == num:
            break
        elif guess > num:
            print("Too high")
        else:
            print("Too low.")

        if amount_guesses <= 0:
            break
        else:
            print("Guess again")
            

    print()
    if(amount_guesses > 0):
        print(f"You've won, you correctly guessed the number is {num} with {amount_guesses} guessed remaining! ")
    else:
        print("You've run out of guesses, you lose")

game()

    