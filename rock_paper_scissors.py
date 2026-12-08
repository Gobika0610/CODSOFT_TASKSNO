
import random

print("===== ROCK PAPER SCISSORS GAME =====")

user_score = 0
computer_score = 0

while True:

    print("\nChoose your option:")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        user = "Rock"
    elif choice == "2":
        user = "Paper"
    elif choice == "3":
        user = "Scissors"
    else:
        print("Invalid choice! Try again.")
        continue

    computer = random.choice(["Rock", "Paper", "Scissors"])

    print("\nYour choice:", user)
    print("Computer choice:", computer)

    if user == computer:
        print("Result: Match Draw!")

    elif (user == "Rock" and computer == "Scissors") or \
         (user == "Paper" and computer == "Rock") or \
         (user == "Scissors" and computer == "Paper"):

        print("Result: You Win!")
        user_score += 1

    else:
        print("Result: Computer Wins!")
        computer_score += 1

    print("\nYour Score:", user_score)
    print("Computer Score:", computer_score)

    play_again = input("\nPlay again? (yes/no): ")

    if play_again.lower() != "yes":
        print("\n===== GAME OVER =====")
        print("Final Your Score:", user_score)
        print("Final Computer Score:", computer_score)
        break
