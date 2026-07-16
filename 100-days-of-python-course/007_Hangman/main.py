import random
import word_list
import hangman_stages

game_won = False
game_lost = False

header = """
╔══════════════════════════════════╗
║    🪢  H A N G M A N  🪢          ║
╚══════════════════════════════════╝
"""
print(header)
print("\n \n Welcome to Hangman!")
print("Difficulty levels: 1 = Easy, 2 = Medium, 3 = Hard, 4 = Expert")
difficulty = input("Please choose a difficulty level (1-4): ").strip()

difficulty_filters = {
    "1": [w for w in word_list.hangman_words if len(w) <= 5],
    "2": [w for w in word_list.hangman_words if 6 <= len(w) <= 7],
    "3": [w for w in word_list.hangman_words if 8 <= len(w) <= 10],
    "4": [w for w in word_list.hangman_words if len(w) >= 11],
}

if difficulty in difficulty_filters:
    filtered_word_list = difficulty_filters[difficulty]
else:
    print("Invalid choice, using all words.")
    filtered_word_list = word_list.hangman_words



# randomly choose a word
chosen_word = random.choice(word_list.hangman_words)
print(chosen_word)
display_word = []
for char in chosen_word:
    display_word += "_"
print("".join(display_word))


correct_count = 0
incorrect_count = 0
while not game_won and not game_lost:
    # ask the user to guess a letter
    user_char = input("Guess a Letter: ")

    # check if it's in the word
    if(not user_char in chosen_word):
            incorrect_count += 1
    else:
        for i in range(len(chosen_word)):
            if chosen_word[i] == user_char:
                display_word[i] = user_char
                correct_count += 1

    
    print(hangman_stages.list[incorrect_count])
    print("".join(display_word))


    if(correct_count >= len(chosen_word)):
        game_won = True

    if(incorrect_count >= len(hangman_stages.list) - 1):
        game_lost = True
        

if game_won:
    print("You win!!")
else:
    print("You lost :(")