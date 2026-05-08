#This file holds all the player's data and a function to display it.
#I store everything in one dictionary so it's easy to pass around the game.
#This is the main player dictionary — like a character sheet in a tabletop RPG.
#I use None for weapon because the player starts with no weapon equipped.
player = {
    "name": "",          
    "job": "",            
    "hp": 100,            
    "max_hp": 100,        
    "atk": 15,           
    "gold": 50,           
    "passive": "",        
    "weapon": None,       
    "weapon_bonus": 0     
}

#This function just prints out all the player's current stats in a neat format.
#I replace underscores with spaces and capitalize the passive name so it looks cleaner.
def show_player_stats():
    print("\n--- PLAYER STATS ---")
    print(f"Name  : {player['name']}")
    print(f"Class : {player['job']}")
    print(f"HP    : {player['hp']} / {player['max_hp']}")
    print(f"ATK   : {player['atk']}")
    print(f"Gold  : {player['gold']}")
    print(f"Skill : {player['passive'].replace('_', ' ').title()}")  
    weapon_display = player['weapon'] if player['weapon'] else "None"  #Show "None" if no weapon equipped
    print(f"Weapon: {weapon_display} (+{player['weapon_bonus']} ATK)")