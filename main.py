from art import logo
from blackjack import init_hand, deal_card, count_hand, get_match_result

player_hand = []
dealer_hand = []

player_score = 0
dealer_score = 0


def build_dealer_hand():
    global dealer_score

    dealing = True

    while dealing:
        dealer_score = count_hand(dealer_hand)

        if dealer_score >= 17:
            dealing = False
        else:
            deal_card(dealer_hand)


def game_loop():
    global player_score

    dealing = True

    while dealing:
        player_score = count_hand(player_hand)

        print(f"Your hand: {player_hand}, current score: {player_score}")
        print(f"Dealer's hand: {dealer_hand}")

        if player_score >= 21:
            dealing = False
            break

        deal_choice = input("Type 'n' to stay or 'y' to hit: ").lower()

        if deal_choice == 'n' or deal_choice == "no":
            dealing = False
        elif deal_choice == 'y' or deal_choice == "yes":
            deal_card(player_hand)
        else:
            print("That's not a valid input.\n")

    build_dealer_hand()

    print(f"\nYour final hand: {player_hand}, final score: {player_score}")
    print(f"Dealer's final hand: {dealer_hand}, final score: {dealer_score}")


if __name__ == '__main__':
    game_running = True

    while game_running:
        print(logo)

        init_hand(player_hand)
        init_hand(dealer_hand)

        game_loop()

        result = get_match_result(player_score, dealer_score)
        if result == 1:
            print("You win!\n")
        elif result == 0:
            print("It's a draw!\n")
        else:
            print("You lose! The dealer won\n")

        user_choice = input("Would you like to play another game of BlackJack? Type 'y' or 'n': ").lower()

        if user_choice == "n" or user_choice == "no":
            print("\nThank you for playing!")
            game_running = False
        else:
            print("\n" * 100)