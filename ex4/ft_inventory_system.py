import sys


def parse_args() -> dict[str, int]:
    inventory: dict[str, int] = {}
    for arg in sys.argv[1:]:
        parts = arg.split(":")
        if len(parts) != 2:
            print(f"Error - invalid parameter '{arg}'")
            continue
        item_name, item_quantity = parts
        try:
            int(item_quantity)
        except ValueError as e:
            print(f"Quantity error for '{item_name}': {e}")
            continue
        if item_name in inventory:
            print(f"Redundant item '{item_name}' - discarding")
            continue
        inventory.update({item_name: int(item_quantity)})
    return inventory


def main() -> None:
    print("=== Inventory System Analysis ===")
    inventory: dict[str, int] = parse_args()
    if not inventory:
        print("Inventory is empty.")
        return
    print("Got inventory: ", inventory)
    print("Item list: ", list(inventory.keys()))
    total_quantity = sum(inventory.values())
    print(f"Total quantity of the {len(inventory)} items: {total_quantity}")
    items_name = list(inventory.keys())
    items_quantity = list(inventory.values())
    for i in range(len(items_name)):
        print(f"Item {items_name[i]} represents "
              f"{round((items_quantity[i] / total_quantity) * 100, 1)}%")
    most_item = items_name[0]
    least_item = items_name[0]
    for item in inventory:
        if inventory[item] > inventory[most_item]:
            most_item = item
        if inventory[item] < inventory[least_item]:
            least_item = item
    print(f"Item most abundant: {most_item} with quantity "
          f"{inventory[most_item]}")
    print(f"Item least abundant: {least_item} with quantity "
          f"{inventory[least_item]}")
    inventory.update({"magic_item": int(1)})
    print("Updated inventory: ", inventory)


if __name__ == "__main__":
    main()
