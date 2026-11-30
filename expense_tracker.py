import json
from pathlib import Path

DATA_FILE = Path("expenses.json")


def load_expenses():
    if not DATA_FILE.exists():
        return []
    with DATA_FILE.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_expenses(expenses):
    with DATA_FILE.open("w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=2)


def add_expense(expenses):
    try:
        amount = float(input("Enter amount: "))
        if amount <= 0:
            print("Amount must be greater than 0.")
            return
    except ValueError:
        print("Invalid amount.")
        return

    category = input("Enter category (e.g., Food, Travel, Books): ").strip() or "General"
    note = input("Enter note (optional): ").strip()

    expenses.append({
        "amount": amount,
        "category": category,
        "note": note,
    })
    save_expenses(expenses)
    print("Expense added and saved!")


def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return

    print("\n--- All Expenses ---")
    total = 0.0
    for idx, item in enumerate(expenses, start=1):
        amt = float(item["amount"])
        total += amt
        note_str = f" ({item['note']})" if item.get("note") else ""
        print(f"{idx}. [{item['category']}] {amt:.2f}{note_str}")
    print(f"Total Spent: {total:.2f}")


def category_summary(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return

    totals = {}
    for item in expenses:
        cat = item["category"]
        totals[cat] = totals.get(cat, 0.0) + float(item["amount"])

    print("\n--- Category Summary ---")
    for cat, amt in sorted(totals.items()):
        print(f"* {cat}: {amt:.2f}")


def main():
    expenses = load_expenses()
    while True:
        print("\n=== Expense Tracker (Python) ===")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Category Summary")
        print("4. Exit")

        choice = input("Choice: ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            category_summary(expenses)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
