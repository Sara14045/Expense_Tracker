from datetime import date
from math import isfinite


def valid_date(text):
    # Converting to a date checks the calendar, including leap years.
    try:
        day = date.fromisoformat(text)
    except ValueError:
        return False

    # Convert it back to check that the input used YYYY-MM-DD.
    return day.isoformat() == text


def enter_expense(expenses):
    day = input("Date (YYYY-MM-DD): ").strip()
    if not valid_date(day):
        print("Enter a valid date as YYYY-MM-DD.")
        return

    category = input("Category: ").strip()
    if not category:
        print("Enter a category.")
        return

    # Convert the amount to a number so we can add it to the total.
    try:
        amount = round(float(input("Amount: ")), 2)
    except ValueError:
        print("Enter a number, such as 12.50.")
        return

    # Reject zero, negative numbers, infinity and NaN.
    if not isfinite(amount) or amount <= 0:
        print("Enter a positive amount of at least 0.01.")
        return

    note = input("Note (optional): ").strip()

    # Each expense is one dictionary. The list can hold many of them.
    expense = {"date": day, "category": category, "amount": amount, "note": note}
    expenses.append(expense)
    print("Expense added.")


def print_expenses(expenses):
    if not expenses:
        print("No expenses to print.")
        return

    # Add each amount as we print its row.
    total = 0
    print("Date | Category | Amount | Note")
    for expense in expenses:
        amount = expense["amount"]
        print(f"{expense['date']} | {expense['category']} | {amount:.2f} | {expense['note']}")
        total += amount

    print(f"Total: {total:.2f}")


def find_expenses(expenses):
    start = input("Start date (YYYY-MM-DD or blank): ").strip()
    end = input("End date (YYYY-MM-DD or blank): ").strip()
    category = input("Category (or blank): ").strip().lower()

    # A blank date leaves that end of the range open.
    if (start and not valid_date(start)) or (end and not valid_date(end)):
        print("Use YYYY-MM-DD for both dates.")
        return

    if start and end and start > end:
        print("The start date must come before or equal the end date.")
        return

    # YYYY-MM-DD puts the year first, so these strings sort by date.
    # Build a separate list so the original expenses are still available.
    matches = []
    for expense in expenses:
        day = expense["date"]
        if start and day < start:
            continue
        if end and day > end:
            continue
        if category and expense["category"].lower() != category:
            continue
        matches.append(expense)

    print_expenses(matches)
