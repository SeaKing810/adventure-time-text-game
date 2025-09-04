"""
Adventure Time Text Adventure Game
A Python-based text adventure game where players navigate rooms, collect 6 items, and avoid the Ice King
to save Princess Bubblegum. Created as a school project by Sean McKenna.
"""


# Define a class to represent each room
class Room:
    def __init__(self, name, description, item, connections):
        self.name = name
        self.description = description
        self.item = item
        self.connections = connections

    def display_info(self):
        print(f"{self.name}: {self.description}")
        print("Item:", self.item)
        print("Connected to:", ', '.join(self.connections))


# Create rooms with their descriptions, items, and connections
rooms = {
    "The Treehouse": Room(
        "The Treehouse",
        "A cozy treehouse in a lush forest, filled with adventure gear.",
        "Adventure Gear",
        {"South": "The Candy Kingdom"}
    ),
    "The Candy Kingdom": Room(
        "The Candy Kingdom",
        "A vibrant and colorful land made entirely of candy.",
        "Candy Sword",
        {"North": "The Treehouse", "South": "The Desert of Dread", "East": "The Fire Kingdom"}
    ),
    "The Fire Kingdom": Room(
        "The Fire Kingdom",
        "A scorching realm with rivers of lava and towering flames.",
        "Fire Shield",
        {"West": "The Candy Kingdom"}
    ),
    "The Desert of Dread": Room(
        "The Desert of Dread",
        "A desolate desert filled with ancient ruins and deadly creatures.",
        "Magic Map",
        {"North": "The Candy Kingdom", "East": "The Forest of Dangers", "South": "The Ice Kingdom"}
    ),
    "The Forest of Dangers": Room(
        "The Forest of Dangers",
        "A dark, eerie forest where magical traps and beasts await.",
        "Mystical Staff",
        {"West": "The Desert of Dread"}
    ),
    "The Ice Kingdom": Room(
        "The Ice Kingdom",
        "A frozen wasteland ruled by the sinister Ice King.",
        "Crown",
        {"North": "The Desert of Dread", "East": "The Crystal Dimension", "South": "The Ice King's Castle"}
    ),
    "The Crystal Dimension": Room(
        "The Crystal Dimension",
        "A mystical floating land filled with shimmering crystals.",
        "Gem",
        {"West": "The Ice Kingdom"}
    ),
    "The Ice King's Castle": Room(
        "The Ice King's Castle",
        "An imposing ice fortress where the Ice King resides.",
        None,
        {"North": "The Ice Kingdom"}
    )
}


# Show game instructions
def show_instructions():
    print("Adventure Time Text Adventure Game")
    print("Collect 6 items to save Princess Bubblegum, or be captured by the Ice King.")
    print("Move commands: go North, go South, go East, go West")
    print("Add to Inventory: get [item name]")
    print("Other commands: help, quit")


# Show player's status
def show_status(current_room, inventory):
    print(f"You are in {current_room.name}")
    print("Inventory:", inventory)
    if current_room.item:
        print(f"You see a {current_room.item}")
    directions = [f"{direction} to {current_room.connections[direction]}" for direction in current_room.connections]
    print("You can go:", ', '.join(directions))


# Main game function
def main():
    show_instructions()
    current_room = rooms["The Treehouse"]
    inventory = []
    items_to_collect = 6

    while True:
        show_status(current_room, inventory)
        command = input("Enter your move: ").lower().strip()

        if command.startswith("go "):
            direction = command.split(" ")[1].capitalize()
            if direction in current_room.connections:
                current_room = rooms[current_room.connections[direction]]
            else:
                print("You can't go that way!")

        elif command.startswith("get "):
            item = ' '.join(command.split(" ")[1:])
            if current_room.item and item.lower() == current_room.item.lower():
                inventory.append(current_room.item)
                print(f"You have picked up the {current_room.item}!")
                current_room.item = None
            else:
                print("That item is not here!")

        elif command == "help":
            show_instructions()

        elif command in ["quit", "exit"]:
            print("Thanks for playing! Goodbye.")
            break

        else:
            print("Invalid command! Try 'go [direction]', 'get [item]', 'help', or 'quit'.")

        if len(inventory) == items_to_collect:
            print("You've saved the princess! You have collected all items and defeated the Ice King!")
            break

        if current_room.name == "The Ice King's Castle" and len(inventory) < items_to_collect:
            print("You've been captured by The Ice King, GAME OVER!")
            break


if __name__ == "__main__":
    main()
