import random

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10]

def sum_cards(card_list):
    if card_list is None:
        return 0

    card_sum = 0
    has_ace = False
    for card in card_list:
        if card == 11:
            has_ace = True
        card_sum += card
    
    if has_ace and card_sum > 21:
        card_sum -= 10
    
    return card_sum

def draw_card(card_list):
    card_list.append(random.choice(cards))
    return card_list



should_play = input("Do you want to play a game of blackjack? (y/n)").lower()


while should_play == "y":
    player_cards = []
    computer_cards = []
    player_sum = 0
    computer_sum = 0

    #get computer over 17 points
    while computer_sum < 17:
        computer_cards = draw_card(computer_cards)
        computer_sum = sum_cards(computer_cards)

    
    #draw starter cards
    player_cards = draw_card(player_cards)
    player_sum = sum_cards(player_cards)
    draw_again = "y"
    
    while draw_again == "y":
        print("\n \n \n")
        player_cards = draw_card(player_cards)
        player_sum = sum_cards(player_cards)

        print(f"Your Cards: [{player_cards}], current score: {player_sum}")
        print(f"Computer's first card: {computer_cards[0]}")

        if player_sum > 21:
            break;
        
        draw_again = input("Type 'y' to get another card, type anything else to pass: ").lower()

    print("\n \n \n")

    print(f"Your final hand: [{player_cards}], final score: {player_sum}")
    print(f"Computers final hand: [{computer_cards}], final score: {computer_sum}")
        
    if player_sum > 21:
        print("You went over. You lose")
    elif computer_sum > 21:
        print("computer went over, you win!")
    elif player_sum == computer_sum:
        print("It's a draw!")
    elif computer_sum > player_sum:
        print("The computer got a higher score, you lose!")
    else:
        print("You won!!")

    should_play = input("Do you want to play a game of blackjack? (y/n)").lower()

