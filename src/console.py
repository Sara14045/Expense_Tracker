# Import the file functions and the expense class.
from local_files import read_list, write_list, write_spreadsheet
from spending_book import SpendingBook


def print_rows(rows):
    if not rows:
        print("There are no expenses to show.")
        return

    # Start the total at zero.
    total = 0
    for row in rows:
        # Round the display to two places, like the amount on a receipt.
        print(f"{row['date']} | {row['category']} | {row['amount']:.2f} | {row['note']}")
        total += row["amount"]

    print(f"Total: {total:.2f}")


def ask_for_expense(book):
    # Ask for the four fields of an expense.
    day = input("Day (YYYY-MM-DD): ").strip()
    group = input("Category: ").strip()
    amount = input("Cost: ").strip()
    detail = input("Short note (optional): ").strip()

    try:
        book.add(day, group, amount, detail)
    except ValueError as error:
        print(error)
        return

    print("Added to the list.")


def ask_for_filter(book):
    # Leave a filter blank to skip it.
    first = input("First day (blank for any): ").strip()
    last = input("Last day (blank for any): ").strip()
    group = input("Category (blank for any): ").strip()

    try:
        rows = book.between(first, last, group)
    except ValueError as error:
        print(error)
        return

    print_rows(rows)


def save_book(book):
    # Ask where to save the current list.
    filename = input("Name of JSON file: ").strip()
    write_list(filename, book.rows)


def open_book(book):
    # Ask which saved list to open.
    filename = input("Name of JSON file: ").strip()
    rows = read_list(filename)

    # None means there was an error. An empty file can still be opened.
    if rows is not None:
        book.rows = rows
        print("Loaded the saved list.")


def start():
    # Start with an empty list of expenses.
    book = SpendingBook()

    # Show the menu until the user quits.
    while True:
        print("\nSpending Log")
        print("A Add a cost     L List costs     F Find costs")
        print("S Save           O Open           C Export CSV")
        print("Q Quit")
        action = input("Enter a letter: ").strip().lower()

        # Run the option that matches the letter.
        if action == "a":
            ask_for_expense(book)
        elif action == "l":
            print_rows(book.rows)
        elif action == "f":
            ask_for_filter(book)
        elif action == "s":
            save_book(book)
        elif action == "o":
            open_book(book)
        elif action == "c":
            # Ask where to save the CSV file.
            filename = input("Name of CSV file: ").strip()
            write_spreadsheet(filename, book.rows)
        elif action == "q":
            break
        else:
            print("Enter one of the letters above.")
