"""Simple text-based JARVIS assistant."""
from datetime import datetime
import random
import webbrowser

print("JARVIS LITE ONLINE — type help for commands")
while True:
    cmd = input("\nYou: ").strip().lower()
    if cmd in ("exit", "quit"):
        print("JARVIS: Goodbye!")
        break
    elif cmd == "time":
        print(datetime.now().strftime("%I:%M:%S %p"))
    elif cmd == "date":
        print(datetime.now().strftime("%A, %d %B %Y"))
    elif cmd == "joke":
        print(random.choice(["Why do programmers hate nature? Too many bugs!", "Python is great at snakes and ladders."]))
    elif cmd == "open youtube":
        webbrowser.open("https://www.youtube.com")
    elif cmd == "open google":
        webbrowser.open("https://www.google.com")
    elif cmd == "help":
        print("Commands: time, date, joke, open youtube, open google, exit")
    else:
        print("Unknown command. Type help.")
