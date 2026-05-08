#This file handles the guard mechanic — reducing damage when the player chooses to defend.
#It's a small file, but keeping it separate makes it easy to change how guarding works later.

def guard_damage_reduction(incoming_damage):
    reduced = incoming_damage // 2
    print(f"You guarded! Damage reduced to {reduced}!")
    return reduced 