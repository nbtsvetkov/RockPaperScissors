from colorama import Fore, Style
import random


rock = "Rock"
paper = "Paper"
scissors = "Scissors"
win_message = (Fore.GREEN + "You Win!")
lose_message = (Fore.RED + "You Lose!")
player_points = 0
computer_points = 0
games = 0

while True:
    print(Style.RESET_ALL)
    player_choice = input("Choose [r]ock, [p]aper or [s]cissors: ").lower()
    computer_choice = random.randint(1, 3)

    if player_choice == "stop":
        print(f"STATS\nGAMES:{games}\nPlayer points:{player_points}\nComputer points:{computer_points}")
        if player_points > computer_points:
            print(win_message)
        elif player_points < computer_points:
            print(lose_message)
        break

    if player_choice == "r":
        player_choice = rock
    elif player_choice == "p":
        player_choice = paper
    elif player_choice == "s":
        player_choice = scissors
    else:
        print("Invalid choice!")
        continue

    if computer_choice == 1:
        computer_choice = rock
    elif computer_choice == 2:
        computer_choice = paper
    else:
        computer_choice = scissors

    print("Computer choice: ", computer_choice)

    if computer_choice == player_choice:
        print("Draw!")
        computer_points += 1
        player_points += 1
        games += 1
    elif computer_choice == rock:
        if player_choice == paper:
            print(win_message)
            player_points += 3
            games += 1
        elif player_choice == scissors:
            print(lose_message)
            computer_points += 3
            games += 1
    elif computer_choice == paper:
        if player_choice == scissors:
            print(win_message)
            player_points += 3
            games += 1
        elif player_choice == rock:
            print(lose_message)
            computer_points += 3
            games += 1
    elif computer_choice == scissors:
        if player_choice == rock:
            print(win_message)
            player_points += 3
            games += 1
        elif player_choice == paper:
            print(lose_message)
            computer_points += 3
            games += 1
