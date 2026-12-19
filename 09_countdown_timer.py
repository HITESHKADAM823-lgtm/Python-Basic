"""A simple countdown timer, up to one hour."""
import time

try:
    seconds = int(input("Countdown seconds (1–3600): "))
except ValueError:
    print("Enter a whole number.")
    raise SystemExit
if not 1 <= seconds <= 3600:
    print("Choose between 1 and 3600.")
    raise SystemExit

try:
    while seconds:
        minutes, secs = divmod(seconds, 60)
        print(f"\rTime left: {minutes:02d}:{secs:02d}", end="", flush=True)
        time.sleep(1)
        seconds -= 1
    print("\r⏰ TIME'S UP!          ")
except KeyboardInterrupt:
    print("\nTimer stopped.")
