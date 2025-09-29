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

    total = 0.0

    try:
        with open("expenses.csv", mode="r") as file:
            reader = csv.reader(file)
            for row in reader:
                print(f"{row[0]} | {row[1]} | ${row[2]} | {row[3]}")

                # add to total (convert string -> float)
                try:
                    total += float(row[2])
                except ValueError:
                    pass  # Skip if amount isn't a number (e.g. bad input)

        print("\n Total Expenses: ${:.2f}".format(total))
    except FileNotFoundError:
        print("No expenses found. Please add some first.")


def filter_by_category():
    category_filter = input("\n Enter category to filter by: ").lower()
    print(f"\n Expenses in category: {category_filter}\n")
    print("date | category | amount | description")

    total = 0.0
    found = False

    try:
        with open("expenses.csv", mode="r") as file:
            reader = csv.reader(file)
            for row in reader:
                if not row:
                    continue
                if row[1].lower() == category_filter:
                    print(f"{row[0]} | {row[1]} | ${row[2]} | {row[3]}")
                    found = True
                    try:
                        total += float(row[2])
                    except ValueError:
                        pass
        if found:
            print("\n Total for this category: ${:.2f}".format(total))
        else:
            print("No Expenses found in this category.")
    except FileExistsError:
        print("No Expenses found. Please add some first!")


if __name__ == "__main__":
    print("💰 Welcome to Expense Tracker")

    while True:
        print("\nChoose an option:")
        print("1. Add Expense")
        print("2. View all expenses")
        print("3. Filter by category")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            filter_by_category()
        elif choice == "4":
            print("Gooby!")
            break
        else:
            print("❌ Invalid choice, Try again.")
