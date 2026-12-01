import typing
import random


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    names = ["Alice", "Bob", "Charlie", "Dylan"]
    events = ["run", "eat", "sleep", "grab", "move", "climb", "swim",
              "release", "use"]
    while True:
        yield (names[random.randint(0, len(names) - 1)],
               events[random.randint(0, len(events) - 1)])


def consume_event(events: list[tuple[str,
                                     str]]) -> typing.Generator[tuple[str,
                                                                      str]]:
    while len(events) > 0:
        to_pop: int = random.randint(0, len(events) - 1)
        event = events[to_pop]
        events.pop(to_pop)
        yield event


def main() -> None:
    events: list[tuple[str, str]] = []
    stream = gen_event()

    print("=== Game Data Stream Processor ===\n")
    for i in range(1000):
        player, action = next(stream)
        print(f"Event {i}: Player {player} did action {action}")

    for i in range(10):
        player, action = next(stream)
        events.append(next(stream))
    print("Built list of 10 events: ", events)

    for event in consume_event(events):
        print("Got event from list:", event)
        print("Remains in list:", events)


if __name__ == "__main__":
    main()
