import random # Used for random opponent, damage, and dodge chances

# -----------------------------
# POKEMON DATA
# Stores player pokemon types and their attacks
# Each attacks has damage value
# -----------------------------

pokemon_types = {
    "Ground": {
        "name": "Golem",
        "attacks": {
            "1": ("Earthquake", 12),
            "2": ("Rock Blast", 10),
            "3": ("Stone Edge", "😎")
        }
    },
    "Water": {
        "name": "Blastoise",
        "attacks": {
            "1": ("Torrent", 10),
            "2": ("Rain Dish", 13),
            "3": ("Mega Launcher", 9)
        }
    },
    "Fire": {
        "name": "Charizard",
        "attacks": {
            "1": ("Air Slash", 12),
            "2": ("Fire Blakst", 10),
            "3": ("Solar Beam", "😎")
        }
    }
}

# -----------------------------
# List of random opponents
# Each opponent starts with 30 HP
# -----------------------------

opponents = [
    {"name": "Pikachu", "hp": 30},
    {"name": "Bulbasaur", "hp": 30},
    {"name": "Onix", "hp": 30},
    {"name": "Lapras", "hp": 30},
    {"name": "Machamp", "hp": 30}
]

MAX_HP = 30 # Maximum health allowed

# -----------------------------
# FUNCTIONS: dodge()
# Determines if an attack is dodged,
# 30% Chance to dodge using random numbers.
# -----------------------------

def dodge():
    """Random dodge chance (30%)."""
    return random.random() < 0.3

# ----------------------------
# FUNCTION: heal()
# Restores HP but never exceeds MAX_HP
# ----------------------------

def heal(current_hp):
    heal_amount = random.randint(6, 10)
    current_hp = min(MAX_HP, current_hp + heal_amount)
    print(f"✨ Healed for {heal_amount} HP ✨ ")
    return current_hp

# ----------------------------
# FUNCTION: attack()
# Handles player attack action and damage
# ----------------------------

def player_attack(choice, opponent_hp, attacks):
    attack_name, damage = attacks[choice]

    if dodge():
        print("💨 Opponent dodged the attack! 💨")
        return opponent_hp

    opponent_hp -= damage
    print(f"🔥 {attack_name} dealt {damage} damage! 🔥")
    return opponent_hp

# ----------------------------
# FUNCTION: opponent_turn()
# Opponent randomly attacks or heals
# ----------------------------

def opponent_turn(player_hp):
    action = random.choice(["attack", "heal"])

    if action == "heal":
        print("!Opponent used Heal!")
        player_hp = player_hp  # no change to player
        return player_hp, True

    damage = random.randint(8, 12)

    if dodge():
        print("💨 You dodged the attack! 💨")
        return player_hp, False

    player_hp -= damage
    print(f"⚔️ Opponent dealt {damage} damage! ⚔️️️")
    return player_hp, False

# ------------------------------
# FUNCTION: Battle()
# Controls one full battle (3 rounds)
# Returns True if player wins, False if loses
# ------------------------------

def battle(player):
    player_hp = MAX_HP
    opponent = random.choice(opponents).copy()
    opponent_hp = opponent["hp"]

    print("\n=====================================")
    print(f"Opponent: A wild {opponent['name']} appeared!")
    print("=======================================")

    # 3 ROUNDS
    for round_num in range(1, 4):
        print(f"\n---------- ROUND {round_num} ----------")
        print(f"Your HP: {player_hp} | Opponent HP: {opponent_hp}")

        print("\nChoose Skill:")
        print("1 - Attack 1")
        print("2 - Attack 2")
        print("3 - Attack 3")
        print("4 - Heal")
        print("")
        
        choice = input("Enter choice: ")
        print("")

        if choice == "4":
            player_hp = heal(player_hp)
        elif choice in ["1", "2", "3"]:
            opponent_hp = player_attack(
                choice,
                opponent_hp,
                player["attacks"]
            )
        else:
            print("Invalid choice!")

        if opponent_hp <= 0:
            print("🏆 Opponent fainted! 🏆")
            return True

        # Opponent turn
        player_hp, _ = opponent_turn(player_hp)

        if player_hp <= 0:
            print("💀 Your Pokémon fainted! 💀")
            return False

    # Decide winner after 3 rounds
    print("\n!Battle Finished!")
    if player_hp > opponent_hp:
        print("✅ You won the battle!")
        return True
    else:
        print("❌ You lost the battle!")
        return False

# -----------------------------
# FUNCTION: start_game
# Main game loop controlling 3 battles
# -----------------------------

def start_game():
    print("===== POKÉMON BATTLE GAME =====")
    print("")
    print("Choose your Pokémon Type:")
    print("1 - Ground")
    print("2 - Water")
    print("3 - Fire")
    print("")

    choice = input("Enter choice: ")

    if choice == "1":
        player = pokemon_types["Ground"]
    elif choice == "2":
        player = pokemon_types["Water"]
    elif choice == "3":
        player = pokemon_types["Fire"]
    else:
        print("Invalid choice!")
        return

    print(f"\n! You selected {player['name']} !")

    battles_won = 0

    while battles_won < 3:
        result = battle(player)

        if result:
            battles_won += 1
            print(f"\n⭐ Battles Won: {battles_won}/3")
        else:
            print("\nYou lost! Restarting from Battle 1...")
            battles_won = 0

    print("\n🎉 VICTORY MESSAGE 🎉")
    print("You defeated all opponents and became a Pokémon Champion!")


# -----------------------------
# START PROGRAM
# Program starts here
# -----------------------------
start_game()