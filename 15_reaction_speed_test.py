"""Measure your reaction time after the GO signal."""
import random
import time

print("REACTION SPEED TEST")
input("Press Enter when ready. Wait for GO, then press Enter fast!")
time.sleep(random.uniform(2.5, 5.0))
print("\n🟢 GO!")
start = time.perf_counter()
input()
ms = (time.perf_counter() - start) * 1000
print(f"Your reaction time: {ms:.0f} milliseconds")
if ms < 200:
    print("Lightning fast!")
elif ms < 350:
    print("Great reflexes!")
else:
    print("Keep practising!")
