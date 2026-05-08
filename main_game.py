#This is the main file that runs the entire game.
#It connects all the other modules together and controls the game loop.

import random
from player_info import player, show_player_stats
from monster_info import monsters, boss
from shop_selection import shop
from attack_system import player_attack
from guard_system import guard_damage_reduction
from job_selection import select_job
from rest import heal

#--- FIGHT FUNCTION ---
#This function runs a full battle between the player and a monster.
#is_boss=False by default, but we pass True when it's the final boss fight.
def fight(monster, is_boss=False):
    print(f"\nA wild {monster['name']} appears!")

    #Keep looping as long as both sides are still alive
    while monster["hp"] > 0 and player["hp"] > 0:
        print(f"\nYour HP : {player['hp']} / {player['max_hp']}")
        print(f"{monster['name']} HP: {monster['hp']}")
        print("\n1 - Attack")
        print("2 - Guard")
        print("3 - Run")

        choice = input("Choose: ")
        guarding = False  #Reset the guard flag at the start of each turn

        if choice == "1":
            player_attack(monster)  #Call the attack function from attack_system.py

        elif choice == "2":
            guarding = True  #Mark that the player is guarding this turn
            print("You brace yourself!")

        elif choice == "3":
            if is_boss:
                print("You can't run from the boss!")
                continue  #Skip the rest of this loop iteration and ask again
            print("You ran away!")
            return "ran"  #End the fight and signal that the player fled

        else:
            print("Invalid choice!")
            continue  #Ask for input again if the choice was invalid

        #Monster's turn — only attacks if it's still alive after the player's action
        if monster["hp"] > 0:
            #Add a small random variance (-2 to +2) to make combat feel less predictable
            enemy_damage = monster["atk"] + random.randint(-2, 2)
            enemy_damage = max(0, enemy_damage)  # Make sure damage never goes negative

            #Rogue passive: 30% chance to completely avoid the attack
            if player["passive"] == "dodge" and random.random() < 0.30:
                print("You dodged the attack!")
            else:
                #If guarding, halve the damage using the guard_system function
                if guarding:
                    enemy_damage = guard_damage_reduction(enemy_damage)
                player["hp"] -= enemy_damage
                if not guarding:
                    print(f"{monster['name']} hits you for {enemy_damage}!")
                #Note: if guarding, the damage message is already printed inside guard_damage_reduction

    #After the loop ends, figure out who won
    if player["hp"] > 0 and monster["hp"] <= 0:
        print(f"\nYou defeated the {monster['name']}!")
        gold_earned = monster["gold"]

        #Warrior passive: earn +5 bonus gold after every kill
        if player["passive"] == "gold_bonus":
            gold_earned += 5
            print("Warrior bonus: +5 extra gold!")

        player["gold"] += gold_earned
        print(f"You gained {gold_earned} gold!")
        return "win"

    elif player["hp"] <= 0:
        #Different death message depending on whether it was a boss fight
        if is_boss:
            print(f"\nThe {monster['name']} has crushed you...")
            print("=== GAME OVER - YOU COULD NOT DEFEAT THE BOSS ===")
        else:
            print("\nYou died... Game Over")
        return "dead"


#--- GAME START ---
print("=== DUNGEON CRAWLER ===")
player["name"] = input("Enter your name: ")
select_job()  #Let the player pick their class before anything else

encounter_count = 0   #Tracks how many encounters have happened (fight or rest both count)
game_over = False     #Flag to break out of the main game loop when the game ends

#--- MAIN GAME LOOP ---
#This loop keeps running until game_over is set to True or the player quits
while not game_over:
    print("\n=== MENU ===")
    print(f"Encounters: {encounter_count} / 5")  #Shows progress toward the boss
    print("1 - Fight")
    print("2 - Shop")
    print("3 - Stats")
    print("4 - Rest (skips an encounter)")
    print("5 - Quit")

    choice = input("Choose: ")

    if choice == "1":
        encounter_count += 1  #Each fight counts as one encounter

        if encounter_count >= 5:
            #Trigger the boss fight at encounter 5
            print("=== BOSS STAGE ===")
            boss_monster = boss[0].copy()  
            result = fight(boss_monster, is_boss=True)
            if result == "win":
                print("\nYOU HAVE BEATEN THE GAME!")
                print(f"Well done, {player['name']} the {player['job']}!")
                print(f"You ended with {player['gold']} gold and {player['hp']} HP remaining.")
            game_over = True  #Either way, the game ends after the boss

        else:
            #Pick a random monster from the list for a normal encounter
            print(f"\nEncounter {encounter_count} of 5")
            monster = random.choice(monsters).copy()  
            result = fight(monster)
            if result == "dead":
                game_over = True  #End the game if the player dies

    elif choice == "2":
        shop()  #Open the shop menu

    elif choice == "3":
        show_player_stats()  #Print the player's current stats

    elif choice == "4":
        #Resting heals the player but uses up an encounter slot
        encounter_count += 1
        heal()
        print(f"You rested and recovered HP. ({player['hp']} / {player['max_hp']})")
        print(f"(Resting skipped an encounter - {encounter_count} / 5)")

        #Check if resting pushed the encounter count to 5 — if so, boss fight triggers
        if encounter_count >= 5:
            print("=== BOSS STAGE ===")
            boss_monster = boss[0].copy()
            result = fight(boss_monster, is_boss=True)
            if result == "win":
                print("\nYOU HAVE BEATEN THE GAME!")
                print(f"Well done, {player['name']} the {player['job']}!")
                print(f"You ended with {player['gold']} gold and {player['hp']} HP remaining.")
            game_over = True

    elif choice == "5":
        print("Goodbye!")
        break  #Exit the loop immediately without setting game_over

    else:
        print("Invalid choice!")