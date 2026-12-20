"""Find the hidden treasure on a 5x5 grid."""
import random
target = (random.randint(1, 5), random.randint(1, 5))
print("TREASURE HUNT: find the treasure in 8 turns!")
print("Enter row and column, both from 1 to 5.")
for turn in range(1, 9):
    try:
        r = int(input(f"\nTurn {turn}/8 — row: "))
        c = int(input("Column: "))
    except ValueError:
        print("Enter whole numbers.")
        continue
    if not (1 <= r <= 5 and 1 <= c <= 5):
        print("Stay inside the map!")
    elif (r, c) == target:
        print("💎 TREASURE FOUND! You win!")
        break
    else:
        print("Not there!")
        print("Move", "down" if r < target[0] else "up" if r > target[0] else "along the same row",
              "and", "right" if c < target[1] else "left" if c > target[1] else "along the same column")
else:
    print(f"Game over! Treasure was at {target}.")
