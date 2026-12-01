import random

achievement = [
    "Boss Slayer",
    "Collector Supreme",
    "Crafting Genius",
    "First Steps",
    "Hidden Path Finder",
    "Master Explorer",
    "Sharp Mind",
    "Speed Runner",
    "Strategist",
    "Survivor",
    "Treasure Hunter",
    "Unstoppable",
    "Untouchable",
    "World Savior",
]


def gen_player_achievements() -> set[str]:
    n = random.randint(3, 8)
    achievement_set: set[str] = set()
    for i in range(n):
        j = random.randint(0, len(achievement) - 1)
        achievement_set.add(achievement[j])
    return achievement_set


def init_player(pseudo: str) -> set[str]:
    set_player = gen_player_achievements()
    print(f"Player {pseudo}: {set_player}")
    return set_player


def main() -> None:
    print("=== Achievement Tracker System ===\n")

    set_alice = init_player("Alice")
    set_bob = init_player("Bob")
    set_charlie = init_player("Charlie")
    set_dylan = init_player("Dylan")

    print("\nAll distinct achievements:",
          set_alice.union(set_bob, set_charlie, set_dylan))

    print("\nOnly Alice has:",
          set_alice.difference(set_bob, set_charlie, set_dylan))
    print("Only Bob has:",
          set_bob.difference(set_alice, set_charlie, set_dylan))
    print("Only Charlie has:",
          set_charlie.difference(set_alice, set_bob, set_dylan))
    print("Only Dylan has:",
          set_dylan.difference(set_alice, set_bob, set_charlie))

    set_achievements = set(achievement)
    print("\nAlice is missing:", set_achievements.difference(set_alice))
    print("Bob is missing:", set_achievements.difference(set_bob))
    print("Charlie is missing:", set_achievements.difference(set_charlie))
    print("Dylan is missing:", set_achievements.difference(set_dylan))


if __name__ == "__main__":
    main()
