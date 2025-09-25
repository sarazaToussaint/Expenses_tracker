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

    print(f"Expense added: {date} | {category} | ${amount} | {description}")


if __name__ == "__main__":
    print("Welcome to Expense Tracker (Day 1)")
    add_expense()
