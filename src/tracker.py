from records import enter_expense, print_expenses, find_expenses
from storage import save_json, open_json, export_csv


def run():
    # This list holds the expenses for the current session.
    expenses = []

    while True:
        # Show the choices again after each action.
        print("\nExpense Tracker")
        print("1. Add an expense")
        print("2. Print all expenses")
        print("3. Filter expenses")
        print("4. Save to JSON")
        print("5. Open a JSON file")
        print("6. Export to CSV")
        print("7. Exit")
        choice = input("Choose 1 to 7: ").strip()

        if choice == "1":
            enter_expense(expenses)
        elif choice == "2":
            print_expenses(expenses)
        elif choice == "3":
            find_expenses(expenses)
        elif choice == "4":
            filename = input("JSON file to save: ").strip()
            save_json(filename, expenses)
        elif choice == "5":
            filename = input("JSON file to open: ").strip()
            opened = open_json(filename)
            # An empty list is a valid file. None means opening failed.
            if opened is not None:
                expenses = opened
                print("Opened file and replaced the current list.")
        elif choice == "6":
            filename = input("CSV file to create: ").strip()
            export_csv(filename, expenses)
        elif choice == "7":
            print("Goodbye! Use option 4 before exiting to keep your changes.")
            break
        else:
            print("Choose a number from 1 to 7.")
