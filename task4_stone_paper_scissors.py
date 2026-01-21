import random
from datetime import datetime


def normalize_choice(text):
    text = text.strip().lower()
    mapping = {
        "s": "stone",
        "r": "rock",
        "stone": "stone",
        "rock": "stone",
        "p": "paper",
        "paper": "paper",
        "scissors": "scissors",
        "scissor": "scissors",
        "c": "scissors",
    }
    return mapping.get(text)


def decide(user, computer):
    if user == computer:
        return "draw"
    if (user, computer) in {("stone", "scissors"), ("paper", "stone"), ("scissors", "paper")}:
        return "win"
    return "lose"


def main():
    print("Stone–Paper–Scissors")
    print("Current date/time:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    options = ["stone", "paper", "scissors"]
    user_raw = input("Enter stone/paper/scissors (or s/p/c): ")
    user = normalize_choice(user_raw)

    if user not in options:
        print("Invalid input")
        return

    computer = random.choice(options)
    result = decide(user, computer)

    print(f"You chose: {user}")
    print(f"Computer chose: {computer}")

    if result == "win":
        print("You win!")
    elif result == "lose":
        print("You lose!")
    else:
        print("It's a draw!")


if __name__ == "__main__":
    main()
