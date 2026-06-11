import random
import time
import os


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def health_bar(current, maximum, width=20):
    filled = int((current / maximum) * width)
    return "[" + "#" * filled + "-" * (width - filled) + "]"


# ── Classes ────────────────────────────────────────────────────────────────────

class Player:
    def __init__(self, name):
        self.name    = name
        self.level   = 1
        self.hp      = 100
        self.max_hp  = 100
        self.attack  = 15
        self.defense = 5
        self.exp     = 0
        self.exp_cap = 100
        self.gold    = 0
        self.potions = 3

    def alive(self):
        return self.hp > 0

    def take_damage(self, amount):
        self.hp = max(0, self.hp - max(1, amount - self.defense + random.randint(-3, 3)))

    def deal_damage(self, enemy):
        dmg = max(1, self.attack - enemy.defense + random.randint(-3, 5))
        enemy.hp = max(0, enemy.hp - dmg)
        return dmg

    def heal(self):
        if self.potions <= 0:
            return 0
        amount = random.randint(30, 50)
        self.hp = min(self.max_hp, self.hp + amount)
        self.potions -= 1
        return amount

    def gain_exp(self, amount):
        self.exp += amount
        if self.exp >= self.exp_cap:
            self.exp -= self.exp_cap
            self.level     += 1
            self.max_hp    += 20
            self.hp         = self.max_hp
            self.attack    += 5
            self.defense   += 2
            self.exp_cap    = int(self.exp_cap * 1.5)
            return True
        return False


class Enemy:
    TEMPLATES = [
        ("Goblin",       30,  8,  2,  20,  10),
        ("Orc",          60, 12,  5,  40,  25),
        ("Dark Knight",  90, 18,  8,  70,  50),
        ("Dragon",      150, 25, 12, 120, 100),
    ]

    def __init__(self, player_level):
        idx = min(player_level - 1, len(self.TEMPLATES) - 1)
        name, hp, atk, dfn, exp, gold = self.TEMPLATES[idx]
        self.name    = name
        self.max_hp  = int(hp  * random.uniform(0.85, 1.15))
        self.hp      = self.max_hp
        self.attack  = int(atk * random.uniform(0.85, 1.15))
        self.defense = dfn
        self.exp     = exp
        self.gold    = gold

    def alive(self):
        return self.hp > 0

    def attack_player(self, player):
        dmg = max(1, self.attack + random.randint(-3, 3))
        player.take_damage(dmg)
        return dmg


# ── Screens ────────────────────────────────────────────────────────────────────

def print_battle_screen(player, enemy):
    clear()
    print("=" * 44)
    print(f"  BATTLE  —  {player.name}  vs  {enemy.name}")
    print("=" * 44)
    hp_bar  = health_bar(player.hp, player.max_hp)
    ehp_bar = health_bar(enemy.hp,  enemy.max_hp)
    print(f"  {player.name:12s} Lv.{player.level:<2}  {hp_bar}  {player.hp}/{player.max_hp} HP")
    print(f"  {enemy.name:16s}  {ehp_bar}  {enemy.hp}/{enemy.max_hp} HP")
    print(f"  Potions: {player.potions}   Gold: {player.gold}")
    print("-" * 44)
    print("  [1] Attack    [2] Use Potion    [3] Run")
    print("-" * 44)


def print_town_screen(player, wins, goal):
    clear()
    print("=" * 44)
    print("  DUNGEON QUEST")
    print("=" * 44)
    print(f"  Hero : {player.name}  (Level {player.level})")
    hp_bar = health_bar(player.hp, player.max_hp)
    print(f"  HP   : {hp_bar}  {player.hp}/{player.max_hp}")
    print(f"  ATK  : {player.attack}   DEF: {player.defense}   Gold: {player.gold}")
    print(f"  EXP  : {player.exp}/{player.exp_cap}   Potions: {player.potions}")
    print(f"  Progress : {wins}/{goal} enemies defeated")
    print("-" * 44)
    print("  [1] Fight    [2] Shop    [3] Quit")
    print("-" * 44)


# ── Gameplay ───────────────────────────────────────────────────────────────────

def battle(player):
    enemy = Enemy(player.level)
    print(f"\n  A wild {enemy.name} appears!\n")
    time.sleep(1)

    while player.alive() and enemy.alive():
        print_battle_screen(player, enemy)
        choice = input("  Choice: ").strip()

        if choice == "1":
            dmg = player.deal_damage(enemy)
            print(f"\n  You hit {enemy.name} for {dmg} damage!")
        elif choice == "2":
            healed = player.heal()
            if healed:
                print(f"\n  You drank a potion and recovered {healed} HP!")
            else:
                print("\n  No potions left!")
        elif choice == "3":
            if random.random() < 0.5:
                print("\n  You ran away safely!")
                time.sleep(1)
                return "ran"
            else:
                print("\n  Couldn't escape!")
        else:
            print("\n  Invalid choice — you froze in fear!")

        time.sleep(0.7)

        if enemy.alive():
            dmg = enemy.attack_player(player)
            print(f"  {enemy.name} strikes you for {dmg} damage!")
            time.sleep(0.8)

    if player.alive():
        leveled = player.gain_exp(enemy.exp)
        player.gold += enemy.gold
        print(f"\n  Victory!  +{enemy.exp} EXP  +{enemy.gold} Gold")
        if leveled:
            print(f"  *** LEVEL UP!  You are now Level {player.level}! ***")
        time.sleep(1.8)
        return "win"

    return "lose"


def shop(player):
    while True:
        clear()
        print("=" * 44)
        print("  SHOP")
        print("=" * 44)
        print(f"  Your Gold: {player.gold}")
        print("-" * 44)
        print("  [1] Potion        — 20 gold  (+30–50 HP)")
        print("  [2] Sharpen sword — 50 gold  (+5 ATK)")
        print("  [3] Reinforce armor— 50 gold  (+3 DEF)")
        print("  [4] Leave shop")
        print("-" * 44)
        choice = input("  Buy: ").strip()

        if choice == "1":
            if player.gold >= 20:
                player.gold   -= 20
                player.potions += 1
                print("  Bought a potion!")
            else:
                print("  Not enough gold!")
        elif choice == "2":
            if player.gold >= 50:
                player.gold   -= 50
                player.attack += 5
                print("  Attack increased by 5!")
            else:
                print("  Not enough gold!")
        elif choice == "3":
            if player.gold >= 50:
                player.gold    -= 50
                player.defense += 3
                print("  Defense increased by 3!")
            else:
                print("  Not enough gold!")
        elif choice == "4":
            break
        else:
            print("  Invalid choice.")
        time.sleep(1)


# ── Main ───────────────────────────────────────────────────────────────────────

def main():
    clear()
    print("=" * 44)
    print("        DUNGEON QUEST")
    print("   A Python terminal RPG")
    print("=" * 44)
    name   = input("  Enter your hero's name: ").strip() or "Hero"
    player = Player(name)
    wins   = 0
    goal   = 10

    print(f"\n  Welcome, {player.name}!")
    print(f"  Defeat {goal} enemies to save the kingdom.")
    time.sleep(2)

    while player.alive() and wins < goal:
        print_town_screen(player, wins, goal)
        action = input("  Choice: ").strip()

        if action == "1":
            result = battle(player)
            if result == "win":
                wins += 1
        elif action == "2":
            shop(player)
        elif action == "3":
            print("\n  Goodbye, brave hero.\n")
            return
        else:
            print("  Invalid choice.")
            time.sleep(0.5)

    clear()
    print("=" * 44)
    if wins >= goal:
        print("  *** YOU WIN! ***")
        print(f"  {player.name} has saved the kingdom!")
        print(f"  Final Level : {player.level}")
        print(f"  Gold earned : {player.gold}")
    else:
        print("  GAME OVER")
        print(f"  {player.name} has fallen in the dungeon.")
        print(f"  Enemies defeated: {wins}/{goal}")
    print("=" * 44)
    print()


if __name__ == "__main__":
    main()
