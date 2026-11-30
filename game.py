# CS161P Final Project: Rock, Paper, Sword
# Tyler Urben 11/25/26
# Project Game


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

