# CS161P Final Project: Rock, Paper, Sword
# Tyler Urben 11/25/26
# Project Game

from random import randint

def title():
    ''' Draws the Title Card for the game with rules and instructions.'''
    line = "=" * 42
    banner = f"""
{line}
{"ROCK, PAPER, SWORD":^42}
{line}
HOW TO PLAY:
  Pick a move to beat the computer.
  - Thrust beats Swing
  - Swing overpowers Parry
  - Parry repels Thrust

DAMAGE RULES:
 Both you and the computer have 10 HP
 Choosing a winning move will deal 3 damage to the computer
 Choosing the same move will deal 1 damage to the computer and you will also take 1 damage
 Choose a losing move will deal 3 damage to you

MOVE OPTIONS:
  [T] Thrust   |   [P] Parry   |   [S] Swing
{line}
"""
    print(banner)

def player_move():
    valid_moves = ("t","thrust","p","parry","s","swing")
    move = input("Choose your move: (T)hrust, (P)arry, or (S)wing. En Garde!  ").strip().lower()

    while move not in valid_moves:
        print("invalid move. Please try again.")
        move = input("Choose your move: (T)hrust, (P)arry, or (S)wing. En Garde!  ").strip().lower()

    comp = randint(1,3)

    if move in ("t","thrust"):
        if comp == 1:
            print("Your opponent thrusts! You trade blows!")
        elif comp == 2:
            print("Your opponent parries! Your attack is deflected!")
        else:
            print("Your opponent swings! You strike them first!")
    if move in ("p","parry"):
        if comp == 1:
            print("Your opponent thrusts! You deflect their attack!")
        elif comp == 2:
            print("Your opponent parries! You trade blows!")
        else:
            print("Your opponent swings! They overpower you!")
    if move in ("s","swing"):
        if comp == 1:
            print("Your opponent thrusts! They strike you first!")
        elif comp == 2:
            print("Your opponent parries! You over power them!")
        else:
            print("Your opponent swings! You trade blows!")