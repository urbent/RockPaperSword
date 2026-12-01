# CS161P Final Project: Rock, Paper, Sword
# Tyler Urben 11/25/26
# Project Main

from game import play_game



def main():
    again = "yes"

    while again not in "no":
        play_game()
        again = input("Play again? (yes or no) ").strip().lower()

if __name__ == '__main__':
    main()