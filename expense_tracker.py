import csv
from datetime import datetime

EXPENSE_FILE = "expenses.csv"


def add_expense():
    """Add a new expense to the CSV file."""

    # Get user input
    date = input("Enter date (YYYY-MM-DD) or leave empty for today: ").strip()
    if not date:
        date = datetime.today().strftime("%Y-%m-%d")

    category = input(
        "Enter category (Enter category (e.g., Food, Transport, Rent): ").strip()
    amount = input("Enter amount: ").strip()
    description = input("Enter description: ").strip()

    with open(EXPENSE_FILE, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print("Expense added")


def view_expenses():
    print("\n Your Expenses:\n")
    try:
        with open("expenses.csv", mode="r") as file:
            reader = csv.reader(file)
            for row in reader:
                print(f"{row[0]} | {row[1]} | ${row[2]} | {row[3]}")
    except FileNotFoundError:
        print("No expenses found.")


if __name__ == "__main__":
    print("💰 Welcome to Expense Tracker")
    print("1. Add Expense")
    print("2. View Expenses")
    choice = input("Choose an option (1 or 2): ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    else:
        print("❌ Invalid choice")
