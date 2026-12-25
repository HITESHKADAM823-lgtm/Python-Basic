import random

player = random.randint(1, 6)
computer = random.randint(1, 6)

print("Player rolled:", player)
print("Computer rolled:", computer)

if player > computer:
    print("Player wins!")
elif player < computer:
    print("Computer wins!")
else:
    print("It's a draw!")
