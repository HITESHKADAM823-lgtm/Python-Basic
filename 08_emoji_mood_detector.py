"""A silly keyword-based mood game; not a real mood assessment."""
moods = {
    "happy": ("😄", "Your vibe is sunshine!"),
    "excited": ("🤩", "Unlimited energy detected!"),
    "sad": ("💙", "Sending a virtual hug. Be kind to yourself."),
    "angry": ("🌋", "Volcano mode! Take a slow breath."),
    "tired": ("😴", "Recharge time. Even superheroes need rest."),
    "love": ("💖", "A heart full of sparkle!"),
    "bored": ("🛸", "Time for a tiny adventure!")
}
print("🎭 THE SILLY MOOD DETECTOR")
sentence = input("How are you feeling? ").lower()
matches = [word for word in moods if word in sentence]
if matches:
    for word in matches:
        emoji, message = moods[word]
        print(emoji, message)
else:
    print("🧩 Mysterious mood detected. You're one of a kind!")
print("Just for fun: this uses simple keyword matching.")
