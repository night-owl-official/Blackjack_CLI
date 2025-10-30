from art import logo
from blackjack import init_hand, deal_card, count_hand, get_match_result

if __name__ == '__main__':
    game_running = True

    player_hand = []
    dealer_hand = []

    while game_running:
        print(logo)

        user_choice = input("Would you like to play another game of BlackJack? Type 'y' or 'n': ").lower()

        if user_choice == "n" or user_choice == "no":
            print("\nThank you for playing!")
            game_running = False
        else:
            print("\n" * 100)