import random

player = random.randint(1, 6)
computer = random.randint(1, 6)

print("Player:", player)
print("Computer:", computer)

if player > computer:
    print("Player Wins!")
elif player < computer:
    print("Computer Wins!")
else:
    print("Draw!")