import random


def main() -> None:
    print("=== Game Data Alchemist ===\n")

    initial_players: list[str] = ["Alice", "bob", "Charlie", "dylan", "Emma",
                                  "Gregory", "john", "kevin", "Liam"]
    print("Initial list of players:", initial_players)

    capitalized_players: list[str] = [name.capitalize()
                                      for name in initial_players]
    print("New list with all names capitalized:", capitalized_players)

    only_capitalized_players: list[str] = [player
                                           for player in initial_players
                                           if player.istitle()]
    print("New list of capitalized names only:",
          only_capitalized_players,
          end="\n\n")

    scores: dict[str, int] = {player: random.randint(0, 1000)
                              for player in capitalized_players}
    print("Score dict:", scores)

    average_score: float = round(sum(scores.values()) / len(scores), 2)
    print("Score average is", average_score)

    high_scores: dict[str, int] = {keys: values
                                   for keys, values in scores.items()
                                   if values > average_score}
    print("High scores:", high_scores)


if __name__ == "__main__":
    main()
