"""Five randomly generated arithmetic questions."""
import random
import time

score = 0
print("⚡ QUICK MATH CHALLENGE — 5 QUESTIONS")
start = time.time()
for number in range(1, 6):
    a, b = random.randint(2, 20), random.randint(2, 20)
    op = random.choice(["+", "-", "*"])
    answer = a + b if op == "+" else a - b if op == "-" else a * b
    try:
        guess = int(input(f"Q{number}: {a} {op} {b} = "))
    except ValueError:
        print(f"Please enter a number. Answer: {answer}")
        continue
    if guess == answer:
        print("Correct! ⚡")
        score += 1
    else:
        print(f"Not quite. The answer was {answer}.")
print(f"\nFinal score: {score}/5")
print(f"Time taken: {time.time() - start:.1f} seconds")
