import random
logo = """  _     _            _    _            _    
|   | |          | |  (_)          | |   
| |__ | | __ _  ___| | ___  __ _  ___| | __
| '_ \| |/ _` |/ __| | |/ / |/ _` |/ __| |/ /
| |_) | | (_| | (__|   <| | (_| | (__|   < 
|_.__/|_|\__,_|\___|_|\_\ |\__,_|\___|_|\_\
                       _/ |                
                      |__/                           """

def pick_card():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    card = random.choice(cards)
    return card


def compare(u_score, c_score):
    if u_score == c_score:
        print("It is a Draw😑")
    elif c_score == 0:
        print("User lost, computer has a blackjack😔")
    elif u_score == 0:
        print("User won, user has a blackjack😀😀")
    elif u_score > 21:
        print("User lost, score went above 21😔")
    elif c_score < 21:
        print("User won, computer score went above 21😀")
    elif u_score > c_score:
        print("You won the Game😀")
    else:
        print("You lost the Game😔")



def play_game():
    user_card = []
    computer_card = []
    computer_score = -1
    user_score = -1
    is_game_over = False

    for m in range(2):
        user_card.append(pick_card())
        computer_card.append(pick_card())

    def calculate_score(cards):
        if sum(cards) == 21 and len(cards) == 0:
            return 0
        if 11 in cards and sum(cards) > 21:
            cards.remove(11)
            cards.append(1)
        return sum(cards)

    while not is_game_over:
        user_score = calculate_score(user_card)
        computer_score = calculate_score(computer_card)

        print(f"Your cards: {user_card}, current_score = {user_score}")
        print(f"Computer_cards: {computer_card[0]}")

        if user_score == 0 or computer_score == 0 or user_score > 21 or computer_score > 21:
            is_game_over = True

        else:
            user_should_deal = input("Press 'y' to pick a card or 'n' to pass:").lower()
            if user_should_deal == "y":
                user_card.append(pick_card())
                computer_card.append(pick_card())
            else:
                is_game_over = True

    print(f"Your cards: {user_card}, current_score = {user_score}")
    print(f"Computer_cards: {computer_card}, Computer_score= {computer_score}")
    compare(user_score, computer_score)

print(logo)
while input("Do you want to play 'y' or 'n'") == "y":
    print("\n"*3)
    print(logo)
    play_game()
