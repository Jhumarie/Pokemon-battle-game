import random # Used for random opponent, damage, and dodge chances

# ---------------------------
# POKEMON DATA
# ---------------------------
pokemon_types = {
    "1": {
        "type": "Ground",
        "name": "Golem",
        "attacks": {
            "1": ("Earthquake", 12),
            "2": ("Rock Blast", 10),
            "3": ("Stone Edge", 15)
        }
    },
    "2": {
        "type": "Water",
        "name": "Blastoise",
        "attacks": {
            "1": ("Torrent", 10),
            "2": ("Rain Dish", 13),
            "3": ("Mega Launcher", 9)
        }
    },
    "3": {
        "type": "Fire",
        "name": "Charizard",
        "attacks": {
            "1": ("Air Slash", 12),
            "2": ("Fire Blast", 10),
            "3": ("Solar Beam", 14)
        }
    }
}

# ---------------------------
# OPPONENTS
# ---------------------------
opponents = [
    {"name": "Pikachu"},
    {"name": "Bulbasaur"},
    {"name": "Onix"},
    {"name": "Lapras"},
    {"name": "Machamp"}
]

MAX_HP = 30

# ---------------------------
# FUNCTIONS
# ---------------------------

def dodge():
    return random.random() < 0.3


def heal(hp):
    heal_amount = random.randint(6, 10)
    hp = min(MAX_HP, hp + heal_amount)
    print(f"✨ Healed for {heal_amount} HP!")
    return hp


def player_attack(choice, opponent_hp, attacks):
    attack_name, damage = attacks[choice]

    if dodge():
        print("💨 Opponent dodged!")
        return opponent_hp

    opponent_hp -= damage
    print(f"🔥 {attack_name} dealt {damage} damage!")
    return opponent_hp


def opponent_turn(player_hp, opponent_hp):
    action = random.choice(["attack", "heal"])

    if action == "heal":
        print("")
        print("💚 Opponent used Heal!")
        heal_amount = random.randint(6, 10)
        opponent_hp = min(MAX_HP, opponent_hp + heal_amount)
        print(f"💚 Opponent healed {heal_amount} HP!")
        return player_hp, opponent_hp

    damage = random.randint(8, 12)

    if dodge():
        print("💨 You dodged!")
        return player_hp, opponent_hp

    player_hp -= damage
    print(f"⚔️ Opponent dealt {damage} damage!")
    return player_hp, opponent_hp


# ---------------------------
# MAIN GAME
# ---------------------------

while True:  # restart loop
    print("\n🎮 POKEMON BATTLE GAME 🎮")

    # Choose Pokemon
    print("\nChoose your Pokémon:")
    print("1. Ground (Golem)")
    print("2. Water (Blastoise)")
    print("3. Fire (Charizard)")

    print("")
    choice = input("Enter choice: ")
    player = pokemon_types.get(choice)

    if not player:
        print("Invalid choice!")
        continue

    print(f"\nYou chose {player['name']}!")

    battles_won = 0

    # 3 battles
    while battles_won < 3:
        opponent = random.choice(opponents)
        print(f"\n⚔️ A wild opponent {opponent['name']} appeared!")

        player_hp = MAX_HP
        opponent_hp = MAX_HP

        # 3 rounds
        for round_num in range(1, 4):
            print(f"\n--- Round {round_num} ---")
            print(f"Your HP: {player_hp} | Opponent HP: {opponent_hp}")

            print("\nChoose action:")
            print("1. Attack 1")
            print("2. Attack 2")
            print("3. Attack 3")
            print("4. Heal")

            print("")
            action = input("Enter choice: ")

            # Player turn
            if action in ["1", "2", "3"]:
                opponent_hp = player_attack(action, opponent_hp, player["attacks"])
            elif action == "4":
                player_hp = heal(player_hp)
            else:
                print("Invalid move!")
                continue

            if opponent_hp <= 0:
                print("")
                print("🏆 You won the battle!")
                battles_won += 1
                break

            # Opponent turn
            player_hp, opponent_hp = opponent_turn(player_hp, opponent_hp)

            if player_hp <= 0:
                print("")
                print("💀 You lost the battle!")
                break

        # Lose condition → restart game
        if player_hp <= 0:
            print("\n🔁 Restarting game...")
            break

    # Win condition
    if battles_won == 3:
        print("\n🎉 CONGRATULATIONS! YOU WON ALL BATTLES! 🎉")
        break
