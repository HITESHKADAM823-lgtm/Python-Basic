"""Five-choice game against the computer. First to 5 points wins."""
import random

choices = ["rock", "paper", "scissors", "lizard", "spock"]
beats = {
    "rock": ["scissors", "lizard"],
    "paper": ["rock", "spock"],
    "scissors": ["paper", "lizard"],
    "lizard": ["spock", "paper"],
    "spock": ["scissors", "rock"]
}
you = computer_score = 0
print("🖖 ROCK • PAPER • SCISSORS • LIZARD • SPOCK")
print("First to 5 points wins. Type quit to stop.")
while you < 5 and computer_score < 5:
    player = input("\nChoose rock/paper/scissors/lizard/spock: ").lower().strip()
    if player in ("quit", "q", "exit"):
        break
    if player not in choices:
        print("Invalid choice. Try again.")
        continue
    cpu = random.choice(choices)
    print(f"You: {player} | Computer: {cpu}")
    if player == cpu:
        print("Tie!")
    elif cpu in beats[player]:
        print("You win this round!")
        you += 1
    else:
        print("Computer wins this round!")
        computer_score += 1
    print(f"Score — You {you} : {computer_score} Computer")
if you == 5:
    print("🏆 YOU ARE THE CHAMPION!")
elif computer_score == 5:
    print("🤖 Computer wins. Rematch?")
else:
    print("Game ended. Thanks for playing!")
