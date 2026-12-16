"""Ask the Magic 8 Ball yes/no questions."""
import random
answers = [
    "Absolutely yes!", "The universe agrees!", "Not a chance!",
    "Ask again after a snack.", "The future looks bright.",
    "My sources say no.", "The stars are undecided.",
    "Probably... but don't quote me!"
]
print("🎱 PYTHON MAGIC 8 BALL — type quit to exit")
while True:
    question = input("\nAsk a yes/no question: ").strip()
    if question.lower() in ("quit", "exit", "q"):
        print("The 8 Ball is going to sleep. Bye!")
        break
    if question:
        print("🔮", random.choice(answers))
    else:
        print("Ask something first!")
