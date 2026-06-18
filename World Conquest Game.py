import random

soldier_count = 100
gold = 100
turn = 0
previous_territories = 4
defenses = {
    "air_defense": False,
    "naval_defense": False,
    "military_fort": False,
    "signal_jammer": False,
    "backup_power": False,
}
unconquered_territories = ["Northland", "Southland", "Eastland", "Westland"]
disasters = ["aerial attack", "naval attack", "invasion", "communication breach", "power outage"]


name = input("Welcome to the world of conquest! You are about to embark on a journey to conquer the world and become the ultimate ruler. Enter your conqueror name to begin your adventure.")
print(f"Welcome, conqueror {name}! Your journey to control the world begins now. You will attack other kingdoms, recruit armies, gather resources, upgrade your defenses, and overcome disasters in this battle for dominance. Good luck, conqueror!")
while soldier_count > 0 and gold > 0:
    print(f"You have {soldier_count} soldiers and {gold} gold. ")
    move = input("What would you like to do? You can attack a territory, but it requires a certain number of soldiers (Northland being the hardest, Southland being the easiest, Eastland and Westland mediocre). Conquering a territory is rewarding (rewards are larger the tougher the territory is to conquer), but you also will take some losses from your own army (battles aren't just free, you know!). Also, failed attacks (meaning you don't have enough soldiers to conquer a territory) will result in losses. Recruiting soldiers means you recieve a certain number of soldiers in exchange for a certain amount of gold. There are three packages to select from - basic, standard, elite (prices will be specified once you want to recruit. You can also gather gold from your territories, and you recieve a random amount of gold, ranging from 10 to 30. After the first three turns, random disasters may strike your empire, causing losses unless you have the proper defense upgrade. Upgrading any of your defenses five defenses costs 25 gold, and when you choose a disaster, you are immune to it throughout the game! Finally, if you want to, you may quit. ").strip().lower() 
    if "attack" in move or "territory" in move:
        backfire_damage = random.randint(10, 30)
        attack_choice = input(f"Which territory would you like to attack? Your option(s) are:{unconquered_territories} ").strip().title()
        if attack_choice not in unconquered_territories:
            print("Invalid territory choice. Please choose a valid territory to attack.")
        elif attack_choice in unconquered_territories:
            if 'Northland' in attack_choice:
                soldiers_needed = random.randint(140, 170)
                print(f"Northland is a heavily fortified territory. You will need at least {soldiers_needed} soldiers to conquer it. You currently have {soldier_count} soldiers.")
                if soldier_count >= soldiers_needed:
                    losses = random.randint(20, 50)
                    soldier_count -= losses
                    print(f"You have successfully conquered Northland! However, you lost {losses} soldiers in the process. You gain 50 gold and 20 soldiers.")
                    gold += 50
                    soldier_count += 20
                    unconquered_territories.remove(attack_choice)
                else:
                    print(f"You do not have enough soldiers to conquer Northland. You lose {backfire_damage} soldiers in the failed attack.")
                    soldier_count -= backfire_damage

            elif 'Southland' in attack_choice:
                soldiers_needed = random.randint(90, 120)
                print(f"Southland is a resource-rich territory. You will need at least {soldiers_needed} soldiers to conquer it. You currently have {soldier_count} soldiers.")
                if soldier_count >= soldiers_needed:
                    losses = random.randint(10, 20)
                    soldier_count -= losses
                    print(f"You have successfully conquered Southland! However, you lost {losses} soldiers in the process. You gain 30 gold and 10 soldiers.")
                    gold += 30
                    soldier_count += 10
                    unconquered_territories.remove(attack_choice)
                else:
                    print(f"You do not have enough soldiers to conquer Southland. You lose {backfire_damage} soldiers in the failed attack.")
                    soldier_count -= backfire_damage
            elif 'Eastland' in attack_choice:
                soldiers_needed = random.randint(110, 140)
                print(f"Eastland is a strategic territory. You will need at least {soldiers_needed} soldiers to conquer it. You currently have {soldier_count} soldiers.")
                if soldier_count >= soldiers_needed:
                    losses = random.randint(20, 30)
                    soldier_count -= losses
                    print(f"You have successfully conquered Eastland! However, you lost {losses} soldiers in the process. You gain 40 gold and 15 soldiers.")
                    gold += 40
                    soldier_count += 15
                    unconquered_territories.remove(attack_choice)
                else:
                    print(f"You do not have enough soldiers to conquer Eastland. You lose {backfire_damage} soldiers in the failed attack.")
                    soldier_count -= backfire_damage
            elif 'Westland' in attack_choice:
                soldiers_needed = random.randint(120, 150)
                print(f"Westland is a wealthy territory. You will need at least {soldiers_needed} soldiers to conquer it. You currently have {soldier_count} soldiers.")
                if soldier_count >= soldiers_needed:
                    losses = random.randint(20, 40)
                    soldier_count -= losses
                    print(f"You have successfully conquered Westland! However, you lost {losses} soldiers in the process. You gain 45 gold and 25 soldiers.")
                    gold += 45
                    soldier_count += 25
                    unconquered_territories.remove(attack_choice)
                else:
                    print(f"You do not have enough soldiers to conquer Westland. You lose {backfire_damage} soldiers in the failed attack.")
                    soldier_count -= backfire_damage

    elif "recruit" in move or "armies" in move:
        draft_level = input("Choose the level of draft for your soldiers (basic, standard, elite). Basic recruits cost 10 gold and give you 10 soldiers, standard recruits cost 20 gold and give you 25 soldiers, and elite recruits cost 50 gold and give you 50 soldiers. ").strip().lower()
        if "basic" in draft_level and gold >= 10:
            soldier_count += 10
            gold -= 10
            print("With the basic draft, you gain 10 soldiers at the cost of 10 gold.")
        elif "standard" in draft_level and gold >= 20:
            soldier_count += 25
            gold -= 20
            print("With the standard draft, you gain 25 soldiers at the cost of 20 gold.")
        elif "elite" in draft_level and gold >= 50:
            soldier_count += 50
            gold -= 50
            print("With the elite draft, you gain 50 soldiers at the cost of 50 gold.")
        else:
            print("Invalid draft choice or insufficient gold.")

    elif "gather" in move or "resources" in move:
        gold_gathered = random.randint(10, 30)
        gold += gold_gathered
        print(f"You have gathered {gold_gathered} gold from your territories.")

    elif "upgrade" in move or "defenses" in move:
        upgrade_choice = input("Which defense would you like to upgrade (air defense, naval defense, military fort, signal jammer, backup power)? This disaster will be prevented from now on. ").strip().lower()
        if "air" in upgrade_choice:
            if defenses["air_defense"]:
                print("You have already upgraded your air defenses. You have lost your turn wasting time.")
            elif gold >= 25:
                defenses["air_defense"] = True
                gold -= 25
                print("You have upgraded your air defenses for the cost of 25 gold. Your territories are now protected from air attacks.")
            elif gold < 25:
                print("You do not have enough gold to upgrade your air defenses.")
        elif "naval" in upgrade_choice:
            if defenses["naval_defense"]:
                print("You have already upgraded your naval defenses. You have lost your turn wasting time.")
            elif gold >= 25:
                defenses["naval_defense"] = True
                gold -= 25
                print("You have upgraded your naval defense for the cost of 25 gold. Your territories are now protected from naval attacks.")
            elif gold < 25:
                print("You do not have enough gold to upgrade your naval defenses.")
        elif "military" in upgrade_choice or "fort" in upgrade_choice:
            if defenses["military_fort"]:
                print("You have already upgraded your military fort. You have lost your turn wasting time.")
            elif gold >= 25:
                defenses["military_fort"] = True
                gold -= 25
                print("You have upgraded your military fort for the cost of 25 gold. Your territories are now protected from ground attacks.")
            elif gold < 25:
                print("You do not have enough gold to upgrade your military fort.")
        elif "signal" in upgrade_choice or "jammer" in upgrade_choice:
            if defenses["signal_jammer"]:
                print("You have already upgraded your signal jammer. You have lost your turn wasting time.")
            elif gold >= 25:
                defenses["signal_jammer"] = True
                gold -= 25
                print("You have upgraded your signal jammer for the cost of 25 gold. Your territories are now protected from electronic attacks.")
            elif gold < 25:
                print("You do not have enough gold to upgrade your signal jammer.")
        elif "backup" in upgrade_choice or "power" in upgrade_choice:
            if defenses["backup_power"]:
                print("You have already upgraded your backup power. You have lost your turn wasting time.")
            elif gold >= 25:
                defenses["backup_power"] = True
                gold -= 25
                print("You have upgraded your backup power for the cost of 25 gold. Your territories are now protected from power outages.")
            elif gold < 25:
                print("You do not have enough gold to upgrade your backup power.")
        else:
            print("Invalid defense choice. Please choose a valid defense to upgrade.")

    elif "quit" in move:
        print("Thank you for playing World Conquest! Goodbye!")
        break

    else:
        print("Invalid move. Please choose attack, recruit, gather, upgrade, or quit.")

    turn += 1

    if soldier_count <= 0:
        break

    elif gold <= 0:
        break

    elif not unconquered_territories:
        break

    if len(unconquered_territories) < previous_territories:
        soldier_count += 5
        gold += 5
        print("Your empire is growing - you've conquered territory! You gain 5 soldiers and 5 gold from your growth.")
        previous_territories = len(unconquered_territories)
    
    if turn <= 3:
        print("No disasters yet — your empire is in a protected phase.")
    else:
        if random.random() < 0.4:
            current_disaster = random.choice(disasters)
            soldier_loss = random.randint(15, 40)
            gold_loss = random.randint(5, 30)

            print(f"A disaster has occurred: {current_disaster}!")

            if current_disaster == "aerial attack" and not defenses["air_defense"]:
                soldier_count -= soldier_loss
                gold -= gold_loss

                print(f"You lost {soldier_loss} soldiers and {gold_loss} gold!")

            elif current_disaster == "naval attack" and not defenses["naval_defense"]:
                soldier_count -= soldier_loss
                gold -= gold_loss

                print(f"You lost {soldier_loss} soldiers and {gold_loss} gold!")

            elif current_disaster == "invasion" and not defenses["military_fort"]:
                soldier_count -= soldier_loss
                gold -= gold_loss

                print(f"You lost {soldier_loss} soldiers and {gold_loss} gold!")

            elif current_disaster == "communication breach" and not defenses["signal_jammer"]:
                soldier_count -= soldier_loss
                gold -= gold_loss

                print(f"You lost {soldier_loss} soldiers and {gold_loss} gold!")

            elif current_disaster == "power outage" and not defenses["backup_power"]:
                soldier_count -= soldier_loss
                gold -= gold_loss

                print(f"You lost {soldier_loss} soldiers and {gold_loss} gold!")

            else:
                print("Your defenses successfully protected you from the disaster!")

if soldier_count <= 0:
    print("Your army has been defeated. Game over!")

elif gold <= 0:
    print("You have run out of gold. Game over!")

elif not unconquered_territories:
    print("Congratulations! You have conquered all territories and become the ultimate ruler of the world!")

else:
    print("Your journey has ended.")