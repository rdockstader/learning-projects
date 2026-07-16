import random

options = [
    """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
    """,
    """
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
    """,
    """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
    """
]



user_input = input("What do you choose? Type 0 for Rock, 1 for Paper, or 2 for Scissors")
valid_input = user_input in ["0","1","2"]

while not valid_input:
    user_input = input(f"{user_input} is not a valid input, Type 0 for Rock, 1 for Paper, or 2 for Scissors")
    valid_input = user_input in ["0","1","2"]

computer_val = random.randint(0, 2)
user_val = int(user_input)

print(options[user_val])

print("computer chose:")

print(options[computer_val])

if user_val == computer_val:
    print("It's a draw!")
elif (user_val == 0 and computer_val == 2) or (user_val == 1 and computer_val == 0) or (user_val == 2 and computer_val == 1):
    print("You win!!")
else:
    print("you lose :(")

