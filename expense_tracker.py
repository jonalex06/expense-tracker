import json
import os

DATA_FILE = 'expenses.json'

def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, 'r') as f:
        return json.load(f)

def save_expenses(expenses):
    with open(DATA_FILE, 'w') as f:
        json.dump(expenses, f, indent=2)

def add_expense(expenses):
    try:
        amount = float(input("Enter amount: $"))
    except ValueError:
        print("Invalid amount!")
        return
    category = input("Enter category (e.g., Food, Transport): ").strip()
    description = input("Enter description: ").strip()
    expenses.append({
        "amount": amount,
        "category": category,
        "description": description
    })
    print("Expense added.")

def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded.")
        return
    print("\nAll Expenses:")
    for i, e in enumerate(expenses, 1):
        print(f"{i}. ${e['amount']:.2f} - {e['category']} - {e['description']}")

def summarize_by_category(expenses):
    summary = {}
    for e in expenses:
        summary[e['category']] = summary.get(e['category'], 0) + e['amount']
    if not summary:
        print("No expenses to summarize.")
        return
    print("\nExpense Summary by Category:")
    for cat, total in summary.items():
        print(f"{cat}: ${total:.2f}")

def main():
    expenses = load_expenses()
    while True:
        print("\nExpense Tracker Menu:")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Summary by Category")
        print("4. Exit")
        choice = input("Choose an option: ").strip()

        if choice == '1':
            add_expense(expenses)
            save_expenses(expenses)
        elif choice == '2':
            view_expenses(expenses)
        elif choice == '3':
            summarize_by_category(expenses)
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
