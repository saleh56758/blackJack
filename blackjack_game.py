import random
def create_deck():
    deck = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11] * 4
    random.shuffle(deck)
    return deck
def calculate_hand_value(hand):
    total = sum(hand)
    aces = hand.count(11)
    while total > 21 and aces:
        total -= 10
        aces -= 1
    return total
def blackjack():
    deck = create_deck()
    player_hand, dealer_hand = [deck.pop(), deck.pop()], [deck.pop(), deck.pop()]
    while True:
        print(f"Player's hand: {player_hand}, total: {calculate_hand_value(player_hand)}")
        choice = input("Do you want to hit or stand? (h/s): ").lower()
        if choice == 'h':
            player_hand.append(deck.pop())
        elif choice == 's':
            break
        else:
            print("Invalid choice. Please enter 'h' or 's'.")
            continue
        if calculate_hand_value(player_hand) > 21:
            print("Player busts! Dealer wins.")
            return
    while calculate_hand_value(dealer_hand) < 17:
        dealer_hand.append(deck.pop())
    player_total, dealer_total = calculate_hand_value(player_hand), calculate_hand_value(dealer_hand)
    print(f"\nDealer's final hand: {dealer_hand}, total: {dealer_total}")   
    if dealer_total > 21 or player_total > dealer_total:
        print("Player wins!")
    elif player_total < dealer_total:
        print("Dealer wins!")
    else:
        print("It's a tie!")
blackjack()
