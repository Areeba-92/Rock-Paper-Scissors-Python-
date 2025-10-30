import random

def game():
    print("Welcome to Rock, Paper, Scissors!")
    score = {"wins": 0, "losses": 0, "ties": 0}

    while True:
        user_choice = input("Enter your choice (rock, paper, scissors): ").lower().strip()

        
        if user_choice not in ["rock", "paper", "scissors"]:
            print(" Invalid input. Please enter rock, paper, or scissors.\n")
            continue 

        computer_choice = random.choice(["rock", "paper", "scissors"])

        print(f"\nYou chose: {user_choice}")
        print(f"Computer chose: {computer_choice}")

        if user_choice == computer_choice:
            print(f"Both players selected {user_choice}. It's a tie!")
            score["ties"] += 1
        elif user_choice == "rock":
            if computer_choice == "scissors":
                print("Rock smashes scissors! You win!")
                score["wins"] += 1
            else:
                print("Paper covers rock! You lose.")
                score["losses"] += 1
        elif user_choice == "paper":
            if computer_choice == "rock":
                print("Paper covers rock! You win!")
                score["wins"] += 1
            else:
                print("Scissors cuts paper! You lose.")
                score["losses"] += 1
        elif user_choice == "scissors":
            if computer_choice == "paper":
                print("Scissors cuts paper! You win!")
                score["wins"] += 1
            else:
                print("Rock smashes scissors! You lose.")
                score["losses"] += 1

        print(f"\nYour score: Wins - {score['wins']}, Losses - {score['losses']}, Ties - {score['ties']}")

        while True:
            try_again = input("\nDo you want to try again? (Y/N): ").lower().strip()
            if try_again in ["y", "yes"]:
                break
            elif try_again in ["n", "no"]:
                print("\nGame Over!")
                print(f"Final Score: Wins - {score['wins']}, Losses - {score['losses']}, Ties - {score['ties']}")
                return
            else:
                print("Invalid input. Please enter Y or N.")

if __name__ == "__main__":
    game()
