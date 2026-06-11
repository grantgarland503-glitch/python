import random


# --- Constants ---
PLAYER_START_HP = 100
ENEMY_HP = 50
INVENTORY = []


# --- Player ---
class Player:
    def __init__(self, name):
        self.name = name
        self.hp = PLAYER_START_HP
        self.attack = 10
        self.inventory = []
        self.gold = 0

    def is_alive(self):
        pass  # TODO: return True if hp > 0

    def take_damage(self, amount):
        pass  # TODO: reduce hp by amount

    def heal(self, amount):
        pass  # TODO: increase hp, capped at PLAYER_START_HP

    def pick_up_item(self, item):
        pass  # TODO: add item to inventory

    def show_stats(self):
        pass  # TODO: print name, hp, gold, inventory


# --- Enemy ---
class Enemy:
    def __init__(self, name, hp, attack):
        self.name = name
        self.hp = hp
        self.attack = attack

    def is_alive(self):
        pass  # TODO: return True if hp > 0

    def take_damage(self, amount):
        pass  # TODO: reduce hp by amount


# --- Combat ---
def combat(player, enemy):
    pass  # TODO: loop until player or enemy is dead
    # - Player attacks enemy
    # - Enemy attacks player
    # - Print round results
    # - Return True if player wins, False if player loses


# --- Room / World ---
def generate_room():
    pass  # TODO: randomly return a room type: "empty", "enemy", "treasure", "shop"


def enter_room(player, room_type):
    pass  # TODO: handle each room type
    # - "empty": nothing happens
    # - "enemy": spawn an enemy, call combat()
    # - "treasure": add gold or item to player
    # - "shop": let player spend gold on items


# --- Game Loop ---
def game_loop(player):
    pass  # TODO: repeat until player dies or wins
    # - Generate a room
    # - Enter the room
    # - Ask player to continue or quit
    # - Check win/loss conditions


# --- Main ---
def main():
    print("Welcome to the Dungeon!")
    name = input("Enter your character's name: ")
    player = Player(name)

    game_loop(player)

    print("Thanks for playing!")


if __name__ == "__main__":
    main()
