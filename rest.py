#This file handles the rest/heal action from the main menu.
#I kept it short and simple — the player just recovers 30 HP when they rest.

from player_info import player  # Need access to player's HP values

def heal():
    #Restore 30 HP, but don't let it go over the player's max HP.
    #if current HP + 30 would exceed max_hp, it just sets HP to max_hp instead.
    player["hp"] = min(player["hp"] + 30, player["max_hp"])