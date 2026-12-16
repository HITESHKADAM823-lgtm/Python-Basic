"""Guess the secret number with hot/cold hints."""
import random

secret = random.randint(1, 100)
previous_distance = None
attempts = 0
print("🧠 NUMBER MIND READER")
print("I'm thinking of a number from 1 to 100. You get 7 guesses!")

while attempts < 7:
    try:
        guess = int(input(f"\nGuess {attempts + 1}/7: "))
    except ValueError:
        print("Enter a whole number.")
        continue
    if not 1 <= guess <= 100:
        print("Choose a number between 1 and 100.")
        continue
    attempts += 1
    distance = abs(secret - guess)
    if distance == 0:
        print(f"🎉 You read my mind! It was {secret}. Guesses: {attempts}")
        break
    print("Too low!" if guess < secret else "Too high!")
    if distance <= 5:
        hint = "🔥 BURNING HOT!"
    elif distance <= 15:
        hint = "Warm!"
    else:
        hint = "Cold!"
    if previous_distance is not None:
        hint += " Getting warmer!" if distance < previous_distance else " Getting colder!"
    print(hint)
    previous_distance = distance
else:
    print(f"Out of guesses! My number was {secret}.")
