import os
import random

petHunger = 70
petHappiness = 40
petEnergy = 50
coins = 30
day = 1

CAT_ART = [
r"""    _._     _,-'""`-._
(,-.`._,'(       |\`-/|
    `-.-' \ )-`( , o o)
          `-    \`_`"'-:"""
]

while True:
    os.system("clear")
    
    print("Your Cat:")
    for line in CAT_ART:
        print(line)
    print("-" * 35)

    print(f"Day {day} | Hunger: {petHunger} | Happiness: {petHappiness} | Energy: {petEnergy} | Coins: {coins}")
    print("Don't let hunger reach 100, happiness reach 0, or energy reach 0\n\n")

    if petHunger >= 100:
        print("Your pet died of hunger oof!, Skill Issue Fr")
        break
    if petHappiness <= 0:
        print("Your pet died of depression Huss Huss Huss")
        break
    if petEnergy <= 0:
        print("Your pet passed out from exhaustion forever.")
        break

    if petHunger <= 0 and petHappiness >= 100:
        print("Damn you successfully nurtured a pet!")
        break

    event_roll = random.randint(1, 4)
    if event_roll == 1:
        found = random.randint(10, 25)
        coins += found
        print(f"Random Event: Your pet found {found} coins on the floor!")
    elif event_roll == 2:
        petHunger = min(100, petHunger + 15)
        print("Random Event: Your pet ate some trash off the floor (+15 Hunger).")

    print("What do you want to do?")
    print("1. Feed Food (-20 Hunger, costs 15 coins)\n2. Play with Pet (+10 Happiness, -15 Energy, earns 10 coins)\n3. Let it Sleep (+30 Energy, +10 Hunger)\n4. Quit")
    choice = input(">").strip()

    if choice == "1":
        if coins < 15:
            print("Bro is broke! You don't have enough coins for food smh.")
            input("Press enter to continue...")
            continue
        petHunger -= 20
        coins -= 15
    elif choice == "2":
        if petEnergy < 15:
            print("Bro is too tired to play, let him sleep smh.")
            input("Press enter to continue...")
            continue
        petHappiness += 10
        petEnergy -= 15
        coins += 10
        print("You played a mini-game and earned 10 coins!")
    elif choice == "3":
        petEnergy += 30
        petHunger += 10
    elif choice == "4":
        print("Bro rage quit smh.")
        break
    else:
        print("Blud type a choice properly!!")
        input("Press enter to continue...")
        continue

    petHunger = max(0, min(100, petHunger))
    petHappiness = max(0, min(100, petHappiness))
    petEnergy = max(0, min(100, petEnergy))

    petHunger += 10
    petHappiness -= 5
    petEnergy -= 5
    day += 1
    
    input("\nPress enter for the next day...")
