import random

choices = ["Rock", "Paper", "Scissors"]

player = input("Enter Rock, Paper or Scissors: ").capitalize()
computer = random.choice(choices)

print("Computer:", computer)

if player == computer:
    print("Draw!")
elif (player == "Rock" and computer == "Scissors") or \
     (player == "Paper" and computer == "Rock") or \
     (player == "Scissors" and computer == "Paper"):
    print("You win!")
else:
    print("Computer wins!")