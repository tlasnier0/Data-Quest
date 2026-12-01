import sys


class ParseError(Exception):
    def __init__(self, message: str = "A Parsing Error has occurred !"):
        super().__init__(message)


def ParseCheck() -> bool:
    if len(sys.argv) < 2:
        return False
    for number in sys.argv[1:]:
        try:
            int(number)
        except ValueError:
            return False
    return True


def PrintScores(scores: list[int]) -> None:
    total: int = 0
    high: int = scores[0]
    low: int = scores[0]
    print("Scores processed: [", end="")
    for i, number in enumerate(scores, start=1):
        total += number
        if low > number:
            low = number
        if high < number:
            high = number
        if len(scores) == i:
            print(number, end="")
        else:
            print(f"{number}, ", end="")
    print("]")
    print(f"Total players: {len(scores)}")
    print(f"total score: {total}")
    print(f"Average score: {float(total / len(scores))}")
    print(f"High score: {high}")
    print(f"Low score: {low}")
    print(f"Score range: {high - low}")


def main() -> None:
    print("=== Player Score Analytics ===")
    try:
        if not ParseCheck():
            raise ParseError("No scores provided. Usage: python3 "
                             "ft_score_analytics.py <score1> <score2> ...")
        scores: list[int] = []
        for number in sys.argv[1:]:
            scores.append(int(number))
        PrintScores(scores)
    except ParseError as e:
        print(e)


if __name__ == "__main__":
    main()
