import random
import time


def print_pause(data):
    time.sleep(1.3)
    print(data)


# Define characters
class Character:
    def __init__(self, name, health, strength):
        self.name = name
        self.health = health
        self.strength = strength

    def attack(self, other):
        damage = random.randint(0, self.strength)
        other.health -= damage
        return damage


# Define player
class Player(Character):
    def __init__(self, name):
        super().__init__(name, health=100, strength=10)
        self.bonus = 0
        self.experience = 0
        self.level = 1

    def level_up(self):
        self.level += 1
        self.strength += 5
        self.health += 20
        print_pause(f"You have leveled up to level {self.level}!")


# Define zombie
class Zombie(Character):
    def __init__(self, level):
        super().__init__(name="Zombie", health=level * 20, strength=level * 5)


# Game introduction
def display_intro():
    print_pause("Welcome to the zombie survival game! ")
    print_pause("You find yourself in a city overrun by zombies.")
    print_pause("Your goal is to survive and find an escape.")


# Player choices
def player_choice():
    print_pause("\nWhat would you like to do?")
    print_pause("1. Search for supplies (you might get a bonus!)")
    print_pause("2. Fight a zombie (you might get a bonus!)")
    print_pause("3. Search for a safe place to rest (you might get a bonus!)")
    print_pause("4. Search for other survivors (you might get a bonus!)")
    print_pause("5. Explore a new area (you might get a bonus!)")
    choice = input("Enter your choice number: ")
    while choice not in ["1", "2", "3", "4", "5"]:
        choice = input("Invalid, enter your choice number: ")
    return choice


# Random events
def random_event():
    events = [
        "You found a first aid kit!",
        "You encountered a zombie and had to fight!",
        "You found some food and water!",
        "A zombie surprised you and you got injured!"
    ]
    return random.choice(events)


# Fighting game
def fight(player, enemy):
    print_pause(f"\nYou are about to face {enemy.name}!")
    while player.health > 0 and enemy.health > 0:
        print_pause(f"Your health: {player.health}, Zombie's health: {enemy.health}")
        action = input("Do you want to attack? (y/n): ")
        while action.lower() not in ["y", "n"]:
            action = input("Invalid, do you want to attack? (y/n): ")
        if action.lower() == "y":
            damage = player.attack(enemy)
            print_pause(f"You caused {damage} damage to the zombie.")
            if enemy.health > 0:
                damage = enemy.attack(player)
                print_pause(f"The zombie caused you {damage} damage.")
        else:
            print_pause("You fled the battle!")
            break
    if player.health <= 0:
        print_pause("You lost the battle. Game over!")
    elif enemy.health <= 0:
        player.experience += 10
        print_pause("You defeated the zombie!")
        print_pause(f"You gained 10 experience points. You now have {player.experience} experience points.")
        if player.experience >= player.level * 20:
            player.level_up()
        player.bonus += 1
        print_pause("You received a bonus: 1 additional bonus!")


# Exploring new areas
def explore_new_area(player):
    areas = [
        "Dark forest",
        "Abandoned building",
        "Ruined shopping mall",
        "Underground tunnel"
    ]
    area = random.choice(areas)
    print_pause(f"You explored the {area}...")
    event = random_event()
    print_pause(event)
    if "first aid kit" in event:
        player.health += 20
        print_pause(f"Your health is now {player.health}")
    elif "injured" in event:
        player.health -= 20
        print_pause(f"Your health is now {player.health}")
    else:
        player.bonus += 1
        print_pause(f"You now have {player.bonus} bonus.")
    player.bonus += 1
    print_pause("You received a bonus: 1 additional bonus!")


# Main game
def play_game():
    while True:
        player_name = input("Enter your name: ")
        player = Player(player_name)
        days_survived = 0

        display_intro()
        start_time = time.time()

        while player.health > 0:
            choice = player_choice()

            if choice == '1':
                print_pause("Searching for supplies...")
                event = random_event()
                print_pause(event)
                if "first aid kit" in event:
                    player.health += 20
                    print_pause(f"Your health is now {player.health}")
                elif "injured" in event:
                    player.health -= 20
                    print_pause(f"Your health is now {player.health}")
                else:
                    player.bonus += 1
                    print_pause(f"You now have {player.bonus} bonus.")
                player.bonus += 1
                print_pause("You received a bonus: 1 additional bonus!")

            elif choice == '2':
                print_pause("Fighting a zombie...")
                zombie = Zombie(level=player.level)
                fight(player, zombie)
                player.bonus += 1
                print_pause("You received a bonus: 1 additional bonus!")

            elif choice == '3':
                print_pause("Searching for a safe place to rest...")
                player.health += 10
                print_pause(f"Your health is now {player.health}")
                player.bonus += 1
                print_pause("You received a bonus: 1 additional bonus!")

            elif choice == '4':
                print_pause("Searching for other survivors...")
                event = random_event()
                print_pause(event)
                if "zombie" in event:
                    player.health -= 20
                    print_pause(f"Your health is now {player.health}")
                else:
                    print_pause("You found a survivor who joined your group!")
                    player.bonus += 1
                    print_pause("You received a bonus: 1 additional bonus!")

            elif choice == '5':
                explore_new_area(player)

            else:
                print_pause("Invalid choice, please try again.")

            days_survived += 1
            print_pause(f"You have survived for {days_survived} days.")

            if player.bonus >= 5:
                print_pause("Congratulations! You have gathered enough bonuses to survive.")
                break

        if player.health <= 0:
            print_pause("You were overrun by zombies. Game over!")

        end_time = time.time()
        total_time = end_time - start_time
        print_pause(f"It took you {total_time:.2f} seconds to play the game.")

        play_again = input("Do you want to play again? (y/n): ")
        while play_again.lower() not in ["y", "n"]:
            play_again = input("Invalid, do you want to play again? (y/n): ")
        if play_again.lower() != 'y':
            break


# Run the game
play_game()
