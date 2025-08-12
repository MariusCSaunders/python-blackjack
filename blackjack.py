import random

# Card suits and values
suits = ['Club', 'Spade', 'Heart', 'Diamond']
values = ['J', 'Q', 'K', 'A'] + list(range(2, 11))

def get_card_value(card_value):
    if card_value in ['J', 'Q', 'K']:
        return 10
    elif card_value == 'A':
        return 11   # can also be 1
    else:
        return card_value

single_deck = [(suit, value, get_card_value(value)) for suit in suits for value in values]

# Creates a deck between 52 and 312 like in blackjack
dealers_deck_size = random.randint(52, 312)

# Build the dealer's deck pile
dealers_deck = [random.choice(single_deck) for _ in range(dealers_deck_size)]

def deal_a_card(dealers_deck):
    return dealers_deck.pop(random.randrange(len(dealers_deck)))

# Function for checking for aces
def account_for_aces(hand):
    total = sum(points for _, _, points in hand)
    aces = sum(1 for _, face, _ in hand if face == "A")
    while total > 21 and aces:
        total -= 10
        aces -= 1
    return total

player_hand = [deal_a_card(dealers_deck) for _ in range(2)]
dealer_hand = [deal_a_card(dealers_deck) for _ in range(2)]

print("------------------------")
print("Dealer's Hand:")
dealer_total = account_for_aces(dealer_hand)
for suit, face, points in dealer_hand:
    print(f"{face} of {suit} (Value: {points})")
print("With a total of", dealer_total)
print("------------------------")

print("------------------------")
print("Player Hand:")
player_total = account_for_aces(player_hand)
for suit, face, points in player_hand:
    print(f"{face} of {suit} (Value: {points})")
print("With a total of", player_total)
print("------------------------")

while True:
    if player_total > 21:
        print("------------------------")
        print("Bust! You lose.")
        break
    choice = input("Do you want to Hit or Stand? (h/s): ").strip().lower()
    if choice == 'h':
        new_card = deal_a_card(dealers_deck)
        player_hand.append(new_card)
        player_total = account_for_aces(player_hand)
        print("------------------------")
        print(f"You drew: {new_card[1]} of {new_card[0]} (Value: {new_card[2]})")
        print("New total:", player_total)
        print("------------------------")
    elif choice == 's':
        print("You chose to stand at", player_total)
        print("------------------------")
        break
    else:
        print("Invalid choice. Please type 'h' or 's'.")

if player_total <= 21:
    print("------------------------")
    print("Dealer's turn...")
    while True:
        dealer_total = account_for_aces(dealer_hand)

        if dealer_total > 21:
            print("Dealer busts! You win.")
            print("------------------------")
            break

        # Peek at the next card
        next_card = dealers_deck[-1]  
        next_total = dealer_total + next_card[2]

        # Dealer's decision
        if next_total <= 21 and (21 - next_total) < (21 - dealer_total):
            print("------------------------")
            print(f"Dealer decides to hit (peeking saw {next_card[1]} of {next_card[0]})")
            dealer_hand.append(deal_a_card(dealers_deck))
            dealer_total = account_for_aces(dealer_hand)
            print("Dealer's new total:", dealer_total)
            print("------------------------")
        else:
            print("Dealer stands at", dealer_total)
            print("------------------------")
            break

    # Who's the winner
    if dealer_total <= 21:
        if dealer_total > player_total:
            print("Dealer wins!")
        elif dealer_total < player_total:
            print("You win!")
        else:
            print("It's a tie!")
