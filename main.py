import random
import json
from colorama import Fore, Style

player = {
    "health": 100,
    "inventory": [],
    "location": "forest"
}

rooms = {
    "forest": {"east": "cave", "south": "village", "item": "sword"},
    "cave": {"west": "forest", "enemy": "goblin"},
    "village": {"north": "forest", "east": "castle"},
    "castle": {"west": "village", "enemy": "dragon"}
}

enemies = {
    "goblin": 40,
    "dragon": 100
}

def show_status():
    print(Fore.CYAN + "\nHealth:", player["health"])
    print("Inventory:", player["inventory"])
    print("Location:", player["location"] + Style.RESET_ALL)

def random_event():
    event = random.choice(["heal", "trap", "nothing"])
    
    if event == "heal":
        player["health"] += 10
        print(Fore.GREEN + "You found a healing potion! +10 health." + Style.RESET_ALL)
        
    elif event == "trap":
        player["health"] -= 10
        print(Fore.RED + "You stepped on a trap! -10 health." + Style.RESET_ALL)

def combat(enemy):
    enemy_health = enemies[enemy]
    print(Fore.RED + f"A wild {enemy} appears!" + Style.RESET_ALL)

    while enemy_health > 0 and player["health"] > 0:
        action = input("Do you want to [attack] or [run]? ").lower()

        if action == "attack":
            damage = random.randint(10, 20)
            enemy_health -= damage
            print(f"You hit the {enemy} for {damage} damage.")

            if enemy_health <= 0:
                print(Fore.GREEN + f"You defeated the {enemy}!" + Style.RESET_ALL)
                return

            enemy_damage = random.randint(5, 15)
            player["health"] -= enemy_damage
            print(f"{enemy} hits you for {enemy_damage}. Your health: {player['health']}")

        elif action == "run":
            print("You escaped!")
            return

def save_game():
    with open("savegame.json", "w") as file:
        json.dump(player, file)
    print("Game saved!")

def load_game():
    global player
    try:
        with open("savegame.json", "r") as file:
            player = json.load(file)
        print("Game loaded!")
    except:
        print("No saved game found.")

def game():
    print(Fore.YELLOW + "Welcome to the Adventure Game!" + Style.RESET_ALL)
    print("Commands: go <direction>, take <item>, inventory, save, load, quit")

    while True:

        if player["health"] <= 0:
            print(Fore.RED + "You died. Game over." + Style.RESET_ALL)
            break

        show_status()
        command = input("> ").lower().split()

        if command[0] == "go":
            direction = command[1]

            if direction in rooms[player["location"]]:
                player["location"] = rooms[player["location"]][direction]
                random_event()

                room = rooms[player["location"]]

                if "enemy" in room:
                    combat(room["enemy"])

                if "item" in room:
                    print("You see a", room["item"])

            else:
                print("You can't go that way.")

        elif command[0] == "take":
            item = command[1]
            room = rooms[player["location"]]

            if "item" in room and room["item"] == item:
                player["inventory"].append(item)
                print("You picked up", item)
                del room["item"]
            else:
                print("Item not found.")

        elif command[0] == "inventory":
            print(player["inventory"])

        elif command[0] == "save":
            save_game()

        elif command[0] == "load":
            load_game()

        elif command[0] == "quit":
            print("Goodbye!")
            break

        else:
            print("Invalid command.")

game()