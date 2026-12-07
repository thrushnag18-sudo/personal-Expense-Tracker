import csv
import os
from datetime import datetime
from collections import defaultdict

FILE = "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]
CATEGORIES = ["Food", "Travel", "Study", "Bills", "Fun"]


# Create the CSV file if it does not exist
def create_file():
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()


# Read all expenses from the CSV file
def load_expenses():
    create_file()
    with open(FILE, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


# Save an expense to the CSV file
def save_expense(expense):
    create_file()
    with open(FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writerow(expense)


# Validate the expense date
def get_date():
    while True:
        date = input("Enter date (YYYY-MM-DD): ").strip()
        try:
            valid_date = datetime.strptime(date, "%Y-%m-%d")
            if valid_date.strftime("%Y-%m-%d") == date:
                return date
        except ValueError:
            pass
        print("Invalid date. Please try again.")


# Validate the expense amount
def get_amount():
    while True:
        try:
            amount = float(input("Enter amount: "))
            if amount > 0:
                return amount
            print("Amount must be greater than zero.")
        except ValueError:
            print("Please enter a valid number.")


# Add a new expense
def add_expense():
    print("\n=== ADD EXPENSE ===")
    date = get_date()

    while True:
        category = input(
            "Enter category (Food/Travel/Study/Bills/Fun): "
        ).strip().title()

        if category in CATEGORIES:
            break
        print("Invalid category. Please try again.")

    description = input("Enter description: ").strip()
    amount = get_amount()

    expense = {
        "date": date,
        "category": category,
        "description": description,
        "amount": f"{amount:.2f}"
    }

    save_expense(expense)
    print("Expense added successfully!")


# Display expenses
def display_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return

    print(f"\n{'Date':<12} {'Category':<12} {'Description':<25} {'Amount':>10}")
    print("-" * 65)

    for expense in expenses:
        print(
            f"{expense['date']:<12} "
            f"{expense['category']:<12} "
            f"{expense['description'][:25]:<25} "
            f"{float(expense['amount']):>10.2f}"
        )


# View all saved expenses
def view_expenses():
    print("\n=== ALL EXPENSES ===")
    expenses = load_expenses()
    display_expenses(expenses)


# Filter expenses by category or month
def filter_expenses():
    expenses = load_expenses()

    print("\n=== FILTER EXPENSES ===")
    print("1. Filter by Category")
    print("2. Filter by Month")

    choice = input("Enter choice (1-2): ").strip()

    if choice == "1":
        category = input("Enter category: ").strip().lower()
        filtered = [
            row for row in expenses
            if row["category"].lower() == category
        ]

    elif choice == "2":
        month = input("Enter month (YYYY-MM): ").strip()
        try:
            if datetime.strptime(month, "%Y-%m").strftime("%Y-%m") != month:
                raise ValueError
        except ValueError:
            print("Invalid month format.")
            return

        filtered = [
            row for row in expenses
            if row["date"][:7] == month
        ]

    else:
        print("Invalid choice.")
        return

    display_expenses(filtered)


# Calculate expense summary
def expense_summary():
    expenses = load_expenses()

    if not expenses:
        print("No expenses available.")
        return

    totals = defaultdict(float)
    grand_total = 0

    for expense in expenses:
        amount = float(expense["amount"])
        totals[expense["category"]] += amount
        grand_total += amount

    print("\n=== EXPENSE SUMMARY ===")

    for category, total in totals.items():
        print(f"{category}: {total:.2f}")

    print(f"\nGrand Total: {grand_total:.2f}")

    biggest = max(
        expenses,
        key=lambda expense: float(expense["amount"])
    )

    print(
        "Biggest Expense:",
        biggest["description"],
        "-",
        biggest["amount"]
    )


# Main menu
def main():
    create_file()

    while True:
        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Expense Summary")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            filter_expenses()
        elif choice == "4":
            expense_summary()
        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()