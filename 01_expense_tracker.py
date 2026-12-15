"""Intermediate Python project: Command-line expense tracker.
Run: python 01_expense_tracker.py
Stores records in expenses.csv in the same folder.
"""
import csv
from datetime import date
from pathlib import Path

FILE = Path(__file__).with_name("expenses.csv")
FIELDS = ["date", "category", "description", "amount"]

def load_expenses():
    if not FILE.exists():
        return []
    with FILE.open("r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def save_expenses(rows):
    with FILE.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)

def add_expense():
    category = input("Category (food/travel/bills/etc.): ").strip()
    description = input("Description: ").strip()
    try:
        amount = float(input("Amount: ₹"))
        if amount <= 0:
            raise ValueError
    except ValueError:
        print("Enter a valid amount greater than zero.")
        return
    rows = load_expenses()
    rows.append({
        "date": date.today().isoformat(),
        "category": category or "Other",
        "description": description,
        "amount": f"{amount:.2f}",
    })
    save_expenses(rows)
    print("Expense saved.")

def show_summary():
    rows = load_expenses()
    if not rows:
        print("No expenses recorded yet.")
        return
    total = sum(float(row["amount"]) for row in rows)
    by_category = {}
    for row in rows:
        by_category[row["category"]] = by_category.get(row["category"], 0) + float(row["amount"])
    print(f"\nTotal spending: ₹{total:.2f}")
    print("Spending by category:")
    for category, amount in sorted(by_category.items()):
        print(f"  {category}: ₹{amount:.2f}")
    print("\nRecent expenses:")
    for row in rows[-10:]:
        print(f"{row['date']} | {row['category']} | {row['description']} | ₹{float(row['amount']):.2f}")

def main():
    while True:
        print("\n=== EXPENSE TRACKER ===")
        print("1. Add expense\n2. View summary\n3. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_expense()
        elif choice == "2":
            show_summary()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
