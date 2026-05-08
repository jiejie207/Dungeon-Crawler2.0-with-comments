#This file handles choosing a class at the start of the game.
#Each class (job) has different stats and a unique passive ability.

from player_info import player  # We update the player dictionary with the chosen job's stats

#All three available classes stored in a dictionary.
#The key ("1", "2", "3") matches what the player types to select it.
jobs = {
    "1": {
        "name": "Warrior",
        "hp": 140,               
        "atk": 18,               
        "gold": 60,              
        "passive": "gold_bonus", 
        "description": "Tough fighter. Earns +5 bonus gold per kill."
    },
    "2": {
        "name": "Mage",
        "hp": 75,                
        "atk": 28,               
        "gold": 40,              
        "passive": "double_strike",  
        "description": "Fragile but powerful. 25% chance to deal double damage."
    },
    "3": {
        "name": "Rogue",
        "hp": 100,               
        "atk": 20,               
        "gold": 50,              
        "passive": "dodge",      
        "description": "Swift and cunning. 30% chance to dodge enemy attacks."
    }
}

def select_job():
    print("\n=== CHOOSE YOUR CLASS ===")

    #Loop through and print each job's details so the player can compare them
    for key, job in jobs.items():
        print(f"{key} - {job['name']}: {job['description']}")
        print(f"    HP: {job['hp']}  ATK: {job['atk']}  Gold: {job['gold']}")

    #Keep asking until the player gives a valid input
    while True:
        choice = input("\nChoose your class (1/2/3): ")
        if choice in jobs:
            job = jobs[choice]

            #Apply the chosen job's stats to the player dictionary
            player["job"] = job["name"]
            player["hp"] = job["hp"]
            player["max_hp"] = job["hp"] 
            player["atk"] = job["atk"]
            player["gold"] = job["gold"]
            player["passive"] = job["passive"]

            print(f"\nYou chose {job['name']}! Your journey begins...")
            break  #Exit the loop once a valid choice is made
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")