import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        try:
            usr_str = input("Enter new coordinates as floats "
                            "in format ’x,y,z’: ").split(",")
            if len(usr_str) != 3:
                print("invalid syntax")
                continue
            for nbr in usr_str:
                try:
                    float(nbr)
                except ValueError as e:
                    print(f"Error on parameter '{nbr}': {e}")
                    break
            else:
                pos = (float(usr_str[0]), float(usr_str[1]), float(usr_str[2]))
                return pos
        except ValueError:
            print("invalid syntax")


def distance_3d(x1: float, y1: float, z1: float,
                x2: float, y2: float, z2: float) -> float:
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2 + (z2 - z1)**2)


def main() -> None:
    print("=== Game Coordinate System ===")
    print("\nGet a first set of coordinates")
    p1 = get_player_pos()
    print(f"Got a first tuple: {p1}")
    x, y, z = p1
    print(f"It includes: X={x}, Y={y}, Z={z}")
    print(f"Distance to center: {round(distance_3d(x, y, z, 0, 0, 0), 4)}")

    print("\nGet a second set of coordinates")
    p2 = get_player_pos()
    print("Distance between the 2 sets of coordinates:",
          round(distance_3d(x, y, z, p2[0], p2[1], p2[2]), 4))


if __name__ == "__main__":
    main()
