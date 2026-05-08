#This file handles the in-game shop where the player can spend gold on upgrades.
#I split it into helper functions to keep things organized.

from player_info import player       #Need player data for gold, HP, ATK, and weapon slot
from weapon_info import weapons_list #Pull in the weapons catalog from weapon_info.py

def showWeapons():
    #Displays all available weapons with their stats, cost, and whether one is already equipped
    print("\n  --- WEAPONS ---")
    for key in weapons_list:
        w = weapons_list[key]

        #If this weapon is currently equipped, mark it so the player knows
        equipped = ""
        if player["weapon"] == w["name"]:
            equipped = " <-- EQUIPPED"

        print(f"  {key} - {w['name']} ({w['description']}) - Cost: {w['cost']} gold{equipped}")
    print("  0 - Go back")

def buyWeapon():
    showWeapons()
    choice = input("  Pick a weapon: ")

    #Player chose to go back without buying anything
    if choice == "0":
        return

    if choice in weapons_list:
        w = weapons_list[choice]

        #Don't let the player waste gold buying a weapon they already have
        if player["weapon"] == w["name"]:
            print(f"You already have this weapon!")
            return

        #Check if the player can afford it before processing the purchase
        if player["gold"] >= w["cost"]:
            player["gold"] -= w["cost"]       
            player["weapon"] = w["name"]      
            player["weapon_bonus"] = w["bonus"]  
            print(f"You bought {w['name']}!")
            print(f"Weapon bonus is now +{w['bonus']} ATK")
        else:
            print("Not enough gold!")
    else:
        print("Invalid!")

def shop():
    print("\n--- SHOP ---")
    print("Gold:", player['gold'])  #Show gold at the top so the player knows what they can afford
    print("1 - +5 ATK     (Cost: 30 gold)")
    print("2 - Heal 30 HP (Cost: 20 gold)")
    print("3 - Buy Weapon")
    print("0 - Exit")

    choice = input("Choose: ")

    if choice == "1":
        #Permanently increase the player's base attack by 5
        if player["gold"] >= 30:
            player["gold"] -= 30
            player["atk"] += 5
            print(f"ATK increased! Now at {player['atk']}.")
        else:
            print("Not enough gold!")

    elif choice == "2":
        #Heal 30 HP, capped at max_hp so we don't overheal
        if player["gold"] >= 20:
            player["gold"] -= 20
            player["hp"] = min(player["hp"] + 30, player["max_hp"])
            print(f"You healed! HP is now {player['hp']} / {player['max_hp']}.")
        else:
            print("Not enough gold!")

    elif choice == "3":
        buyWeapon()  #Hand off to the weapon sub-menu

    elif choice == "0":
        print("Leaving shop...")

    else:
        print("Invalid choice!")