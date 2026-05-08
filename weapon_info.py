#This file contains all the weapons available in the shop.
#I put this in a separate file so the shop and weapon list are easy to manage independently.
#weapons_list is a dictionary where each key ("1", "2", etc.) matches what the player types to buy it.
#Each weapon has a display name, an ATK bonus added on top of base attack, a gold cost, and a short description.
weapons_list = {
    "1": {"name": "Iron Sword",    "bonus": 8,  "cost": 40,  "description": "+8 ATK"},   
    "2": {"name": "Steel Axe",     "bonus": 15, "cost": 70,  "description": "+15 ATK"},  
    "3": {"name": "Shadow Dagger", "bonus": 12, "cost": 55,  "description": "+12 ATK"},  
    "4": {"name": "Arcane Staff",  "bonus": 20, "cost": 90,  "description": "+20 ATK"}, 
}