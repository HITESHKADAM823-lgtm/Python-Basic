"""Matrix-style terminal rain. Press Ctrl+C to stop."""
import random
import shutil
import time

chars = "01ABCDEFGHIJKLMNOPQRSTUVWXYZ#$%&"
width = min(shutil.get_terminal_size((80, 24)).columns, 120)
print("MATRIX RAIN — press Ctrl+C to stop")
try:
    while True:
        line = "".join(random.choice(chars) if random.random() < 0.7 else " " for _ in range(width))
        print("\\033[32m" + line + "\\033[0m", flush=True)
        time.sleep(0.06)
except KeyboardInterrupt:
    print("\\033[0m\\nMatrix session ended.")
