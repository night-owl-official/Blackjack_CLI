from random import choice as choose_random_element

blackjack = 21

cards = {
    'A': [1, 11],
    '2': 2,
    '3': 3,
    '4': 4,
    '5': 5,
    '6': 6,
    '7': 7,
    '8': 8,
    '9': 9,
    '10': 10,
    'J': 10,
    'Q': 10,
    'K': 10
}


def get_random_card() -> str:
    """
    Gets a random card from the deck at random and gives it out.
    :return: A card from the deck.
    """

    card_key = choose_random_element(list(cards.keys()))
    return card_key


def init_hand(hand: list):
    """
    Initializes the given hand by clearing it first and successively adding two random cards to it.
    :param hand: Hand to initialize
    """

    hand.clear()

    for _ in range(2):
        hand.append(get_random_card())


def deal_card(hand: list):
    """
    Adds a random card to the given hand.
    :param hand: Hand to add cards to.
    """

    hand.append(get_random_card())


def get_card_value(card):
    """
    Evaluates the given card to extract its value. Aces are counted as 11 by default at this stage.
    If a card doesn't exist, it will give it a random value from the given list of values.
    :param card: The card to evaluate.
    :return: The value of the card.
    """

    if card == 'A':
        return cards['A'][1]

    if card in cards:
        return cards[card]

    return cards[get_random_card()]


def true_count_hand(count_total_no_ace, ace_total):
    """
    Counts the final cards value including aces, which get counted as either one or eleven
    based on the total count calculated prior to this call.
    :param count_total_no_ace: The cards value count excluding aces
    :param ace_total: The number of aces in the hand
    :return: The final cards value including aces
    """

    if ace_total <= 0:
        return count_total_no_ace

    true_count_total = count_total_no_ace

    for _ in range(ace_total - 1):
        true_count_total += cards["A"][0]

    if true_count_total + cards["A"][1] > blackjack:
        return true_count_total + cards["A"][0]
    else:
        return true_count_total + cards["A"][1]


def count_hand(hand: list):
    """
    Counts all the cards in the given hand not counting the aces, which will be counted separately
    by another function called by this function.
    :param hand: The hand to count
    :return: The total count including the aces
    """

    running_total = 0
    ace_count = 0

    for card_key in hand:
        if card_key == 'A':
            ace_count += 1
            continue

        running_total += get_card_value(card_key)

    return true_count_hand(running_total, ace_count)


def get_match_result(player_final_count, dealer_final_count):
    """
    Compares the final count for both the player and the dealer
    :param player_final_count: The final cards count in the player's hand
    :param dealer_final_count: The final cards count in the dealer's hand
    :return: 1 when the player wins, 0 for a draw and 2 when the dealer wins
    """

    if dealer_final_count > blackjack or (dealer_final_count < player_final_count <= blackjack):
        return 1

    if player_final_count == dealer_final_count:
        return 0

    return 2
