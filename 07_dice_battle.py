"""Two-player dice battle: highest roll wins each of three rounds."""
import random

scores = [0, 0]
print("🎲 DICE BATTLE — 3 ROUNDS")
for round_no in range(1, 4):
    input(f"Round {round_no}: press Enter to roll...")
    a, b = random.randint(1, 6), random.randint(1, 6)
    print(f"Player 1: {a} | Player 2: {b}")
    if a > b:
        scores[0] += 1
        print("Player 1 wins this round!")
    elif b > a:
        scores[1] += 1
        print("Player 2 wins this round!")
    else:
        print("Draw!")
print(f"Final score: Player 1 = {scores[0]}, Player 2 = {scores[1]}")
if scores[0] > scores[1]:
    print("🏆 PLAYER 1 WINS!")
elif scores[1] > scores[0]:
    print("🏆 PLAYER 2 WINS!")
else:
    print("🤝 IT'S A DRAW!")
