#This file stores all the enemy data for the game.
#I separated it from the main file so it's easier to add new monsters later.
#This is a list of regular monsters the player can fight during normal encounters.
#Each monster is a dictionary with a name, HP, attack power, and gold reward.
monsters = [
    {"name": "Goblin",   "hp": 30, "atk": 8,  "gold": 10},  
    {"name": "Orc",      "hp": 50, "atk": 12, "gold": 20},  
    {"name": "Skeleton", "hp": 40, "atk": 10, "gold": 15}   
]

#The boss is stored separately in its own list because it's a special encounter.
#It only appears at the 5th encounter and you can't run from it.
boss = [
    {"name": "Skeleton Dragon", "hp": 100, "atk": 15, "gold": 67},  #Final boss — high HP and reward
]