print("Welcome to treasure Island!")
print("Your mission is to find the treasure.")

path_choice = input("You find yourself at a fork in the road do you pick the left or the right path? (left/right)").lower()

game_won = False
valid_choice = False

def game_over():
    if game_won:
        print("You won the game, good job! you get the treasure!!")
    else:
        print("Sorry, you lose! try harder next time, ehh?")

    exit()

## fork in the road

while not valid_choice:
    if path_choice == "right":
        print("you have chosen poorly, you were eaten by a tiger")
        game_over()
        valid_choice = True
    elif path_choice == "left":
        print("You continue safely down the path")
        valid_choice = True
    else:
        path_choice = input(f"{path_choice} is invalid, please type either left or right").lower()


## swim or wait

valid_choice = False
swim_choice = input("you find yourself at a vast river. Do you swim or wait for the ferry boat? (swim/wait)").lower()


while not valid_choice:
    if swim_choice == "swim": 
        print("You tried your hardest, but your calf crammed up halfway through the river and your drowned....")
        game_over()
        valid_choice = True
    elif swim_choice == "wait":
        print("you board the board, and you make it safely to the other side of the river.")
        valid_choice = True
    else:
        swim_choice = input(f"{path_choice} is invalid, please type either swim or wait").lower()

## which door

valid_choice = False
door_choice = input("You see a house, and enter it. Insider there are three doors. one red, one yellow, on blue. Which do you enter? (red/yellow/blue)").lower()

while not valid_choice:
    if door_choice == "red" or door_choice == "blue":
        print("You have chosen the wrong door, and have met a very sorry fate.")
        game_over()
        valid_choice = True
    elif door_choice == "yellow":
        print("You have chosen the correct door and are greeted by vast amounts of treasure, such that you have never beheld in your life!!")
        game_won = True
        valid_choice = True
    else:
        door_choice = input(f"{path_choice} is invalid, please type either swim or wait").lower()

game_over()