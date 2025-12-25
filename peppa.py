#dice roller
#● ┌ ┐ ─ │ └ ┘
dice_art ={
    1: ("┌─────────┐",
        "│         │",
        "│    ●    │",
        "│         │",
        "└─────────┘"),
    2: ("┌─────────┐",
        "│         │",
        "│  ●   ●  │",
        "│         │",
        "└─────────┘"),
    3: ("┌─────────┐",
        "│ ●       │",
        "│    ●    │",
        "│       ● │",
        "└─────────┘"),
    4: ("┌─────────┐",
        "│ ●     ● │",
        "│         │",
        "│ ●     ● │",
        "└─────────┘"),
    5: ("┌─────────┐",
        "│ ●     ● │",
        "│    ●    │",
        "│ ●     ● │",
        "└─────────┘"),
    6: ("┌─────────┐",
        "│ ●     ● │",
        "│ ●     ● │",
        "│ ●     ● │",
        "└─────────┘")
}
import random

dice = []
total = 0

print("Welcome to Dice Roller")
user_input = int(input("How many dice do you want to roll? -> "))

for _ in range(user_input):
    dice.append(random.randint(1, 6))

for die in range(user_input):
    for line in dice_art[dice[die]]:
        print(line)
    print()  # space between dice

for die in dice:
    total += die

print(f"Total: {total}")

