#This file handles how the player attacks enemies.
#I separated attack logic here so the main fight loop stays clean and readable.

import random
from player_info import player  #Need the player data to know their ATK and passive

def player_attack(monster):
    #Calculate total damage: base ATK plus any bonus from the equipped weapon
    damage = player["atk"] + player["weapon_bonus"]

    #If the player has a weapon equipped, print its name before the damage message
    if player["weapon"]:
        print(f"[{player['weapon']}] ", end="")

    if player["passive"] == "double_strike" and random.random() < 0.25:
        damage *= 2
        print("Double Strike! Your spell hits twice as hard!")

    #Apply the damage to the monster and show the result
    monster["hp"] -= damage
    print(f"You dealt {damage} damage!")