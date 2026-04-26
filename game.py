import random


#^STONE PAPER SCISSORS
def stone_paper_scissors():

    print("\n Stone Paper Scissors Game ")

    choices = ["stone", "paper", "scissors"]

    user = input("Enter stone / paper / scissors: ").lower()

    if user not in choices:
        print("Invalid choice")
        return

    computer = random.choice(choices)

    print("You chose      :", user)
    print("Computer chose :", computer)

    if user == computer:
        print("Result : Draw")

    elif (user == "stone" and computer == "scissors") or \
         (user == "paper" and computer == "stone") or \
         (user == "scissors" and computer == "paper"):

        print("Result : You Win!")

    else:
        print("Result : Computer Wins!")


#^DICE GAME
def dice_game():

    print("\n  Dice Roll Game  ")

    user = random.randint(1, 6)
    computer = random.randint(1, 6)

    print("You rolled      :", user)
    print("Computer rolled :", computer)

    if user > computer:
        print("Result : You Win!")

    elif computer > user:
        print("Result : Computer Wins!")

    else:
        print("Result : Draw")


#!MAIN BODY
def menu():

    while True:

        print("\n GAME MENU ")
        print("1. Stone Paper Scissors")
        print("2. Dice Roll Game")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            stone_paper_scissors()

        elif choice == "2":
            dice_game()

        elif choice == "3":
            print("Exiting Game")
            break

        else:
            print("Invalid choice")


# Start program
menu()