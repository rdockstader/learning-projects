import random

import art
import game_data
# game data field: name, follower_count, description, country

print(art.logo)

def get_random_data(exclude_data):
    return random.choice([x for x in game_data.data if x != exclude_data])

def get_display_string(data):
    return f"{data['name']}, a {data['description']} from {data['country']}"

def get_user_input():
    while True:
        user_input = input("Who has more followers? Type 'A' or 'B': ").lower().strip()

        if user_input in ("a", "b"):
            return user_input
        else:
            print(f"{user_input} is not a valid input please enter A or B")

def compare_choices(a, b):
    if a["follower_count"] >= b["follower_count"]:
        return "a"
    else:
        return "b"

game_over = False
correct_count = 0
choice_a = get_random_data("")

while not game_over:
    print(f"Compare A: {get_display_string(choice_a)}")

    print(art.vs)

    choice_b = get_random_data(choice_a)
    print(f"Against B: {get_display_string(choice_b)}")

    user_choice = get_user_input()
    correct_choice = compare_choices(choice_a, choice_b)
    if user_choice == correct_choice:
        correct_count += 1
        print(f"You're right! Current Score: {correct_count}")
        if correct_choice == "b":
            choice_a = choice_b
    else:
        game_over = True


print(f"Sorry, that's wrong. Final Score: {correct_count}")