import random

TOTAL_ROUNDS = 5

def intro():
    print("""
-----------------------------------------
-----------------------------------------
            SNAKE WATER GUN
-----------------------------------------
-----------------------------------------
Choose your weapon:\n
1.Snake
2.Water
3.Gun\n""")


def player_input():
    player_choice = input("Enter your choice: ").strip()

    if player_choice in ("1", "2", "3"):
        player_choice = int(player_choice)
        return player_choice
    
    else:
        print("\nPlease enter 1, 2 or 3!\n")
        return None
    

def display_choices(weapons, player_choice, computer_choice):
    print(f"\nYou chose: {weapons[player_choice]}")
    print(f"Computer chose: {weapons[computer_choice]}\n")
    

def winner(player_choice, computer_choice):
    difference = (player_choice - computer_choice) % 3

    if difference == 2:
        return "player"
    
    elif difference == 1:
        return "computer"

    else:
        return "draw"


def score_calculator(champion, player_score, computer_score):
    if champion == "player":
        print("\nCongratulations! You won this round.\n")
        player_score += 1 
    
    elif champion == "computer":
        print("\nOops! You lost this round.\n")
        computer_score += 1
    
    else:
        print("\nThis round ends with a draw.\n")

    return player_score, computer_score
     

def display_score(player_score, computer_score):
    print("-----------------------------------------")
    print(f"PLAYER SCORE: {player_score}")
    print(f"COMPUTER SCORE: {computer_score}")
    print("-----------------------------------------\n")


def display_result(player_score, computer_score):
    if player_score > computer_score:
        print("Final winner: PLAYER\n")
    
    elif player_score < computer_score:
        print("Final winner: COMPUTER\n")
    
    else:
        print("It is DRAWN.\n")
    
    
def game():
    intro()

    weapons = {
        1 : "Snake",
        2 : "Water",
        3 : "Gun"
    }

    player_score = 0
    computer_score = 0

    i = 0

    while i < TOTAL_ROUNDS:
        print(f"\n--------------ROUND {i + 1}----------------\n")

        player_choice = player_input()
        if player_choice is None:
            continue

        computer_choice = random.choice([1, 2, 3])
        
        champion = winner(player_choice, computer_choice)
    
        display_choices(weapons, player_choice, computer_choice)

        player_score, computer_score = score_calculator(champion, player_score, computer_score)

        display_score(player_score, computer_score)

        i += 1

    display_result(player_score, computer_score)


def replay():
    while True:
        ques = input("Play another round? (Yes/No): ").strip().lower()

        if ques in ("yes", "y"):
            game()

        elif ques in ("no", "n"):
            print("\nNext time!\n")
            break

        else:
            print("\nPlease enter Yes or No.\n")


if __name__ == "__main__":
    game()
    replay()
