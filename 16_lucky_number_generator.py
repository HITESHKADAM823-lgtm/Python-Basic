"""Generate random lucky numbers for entertainment only."""
import random

print("🍀 LUCKY NUMBER GENERATOR")
print("For fun only — these numbers do not predict lottery results.")
nums = sorted(random.sample(range(1, 50), 6))
bonus = random.randint(1, 10)
print("Your numbers:", "  ".join(f"{n:02d}" for n in nums))
print("Bonus number:", f"{bonus:02d}")
