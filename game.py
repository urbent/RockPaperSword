# CS161P Final Project: Rock, Paper, Sword
# Tyler Urben 11/25/26
# Project Game

import random

STARTING_HP = 10
TIE_DAMAGE = 1
LOSS_DAMAGE = 3


def title():
    ''' Draws the Title Card for the game with rules and instructions.'''
    banner = f"""
==========================================
{"ROCK, PAPER, SWORD":^42}
==========================================
HOW TO PLAY:
  Pick a move to beat the opponent.
  - Thrust beats Swing
  - Swing overpowers Parry
  - Parry repels Thrust

DAMAGE RULES:
 Both you and the opponent have {STARTING_HP} HP
 Choosing a winning move will deal {LOSS_DAMAGE} damage to the opponent
 Choosing the same move will deal {TIE_DAMAGE} damage to the opponent and you will also take {TIE_DAMAGE} damage
 Choosing a losing move will deal {LOSS_DAMAGE} damage to you

MOVE OPTIONS:
  [T] Thrust   |   [P] Parry   |   [S] Swing
==========================================
"""
    print(banner)


def play_game():
    '''Loops rounds until a winner is determined'''
    title()

    player_hp = STARTING_HP
    enemy_hp = STARTING_HP

    while player_hp > 0 and enemy_hp > 0:
        result = play_round()
        player_hp, enemy_hp = damage(result, player_hp, enemy_hp)
        print(f"Player HP: {player_hp} | Enemy HP: {enemy_hp}")

    if player_hp == 0 and enemy_hp == 0:
        print("You draw! A worthy rival!")
    elif player_hp == 0:
        print("You lost! Your honor will never recover!")
    else:
        print("You won! Glory!")


def play_round():
    '''Plays a single round'''
    p_move = player_move()
    e_move = enemy_move()
    print(flavor(p_move,e_move))
    results = resolve(p_move,e_move)
    return results

def player_move():
    '''Get player move with input validation'''
    valid_moves = ("t","thrust","p","parry","s","swing")
    move = input("Choose your move: (T)hrust, (P)arry, or (S)wing. En Garde!  ").strip().lower()

    while move not in valid_moves:
        print("Invalid move. Please try again.")
        move = input("Choose your move: (T)hrust, (P)arry, or (S)wing. En Garde!  ").strip().lower()

    if move in ("t","thrust"):
        return "thrust"
    elif move in ("p","parry"):
        return "parry"
    else:
        return "swing"


def enemy_move():
    '''Generate enemy move'''
    moves = ("parry","thrust","swing")
    enemy_move = random.choice(moves)
    return enemy_move


def resolve(player_move, enemy_move):
    '''Determine results of the round'''
    if player_move == "thrust":
        if enemy_move == "thrust":
            return "tie"
        elif enemy_move == "parry":
            return "lose"
        else:
            return "win"
    
    if player_move == "parry":
        if enemy_move == "thrust":
            return "win"
        elif enemy_move == "parry":
            return "tie"
        else:
            return "lose"
    
    if player_move == "swing":
        if enemy_move == "thrust":
            return "lose"
        elif enemy_move == "parry":
            return "win"
        else:
            return "tie"


def flavor(player_move, enemy_move):
    '''Get flavor text based on used moves'''
    flavor = {
         ("thrust", "thrust"): "Your opponent thrusts! You trade blows!",
         ("thrust", "parry"): "Your opponent parries! They deflect your attack!",
         ("thrust", "swing"): "Your opponent swings! You strike them first!",
         ("parry", "thrust"): "Your opponent thrusts! You deflect their attack!",
         ("parry", "parry"): "Your opponent parries! You trade blows!",
         ("parry", "swing"): "Your opponent swings! They overpower you!",
         ("swing", "thrust"): "Your opponent thrusts! They strike you first!",
         ("swing", "parry"): "Your opponent parries! You overpower them!",
         ("swing", "swing"): "Your opponent swings! You trade blows!"
    }
    return flavor[player_move,enemy_move]


def damage(result, player_hp, enemy_hp):
    '''Determine damage and update HP'''
    if result == "tie":
        player_hp -= TIE_DAMAGE
        enemy_hp -= TIE_DAMAGE
    elif result == "win":
        enemy_hp -= LOSS_DAMAGE
    else:
        player_hp -= LOSS_DAMAGE
    
    if player_hp < 0:
        player_hp = 0
    if enemy_hp < 0:
        enemy_hp = 0
    
    return player_hp, enemy_hp