# Spending Log

This is the revised file-based version of the expense tracker. The shared Python modules use the same names as the final project.

## Run

From this folder, run `python src/main.py` with Python 3.7 or newer. The program uses the Python standard library.

| Letter | Action |
| --- | --- |
| A | Add an expense with a date, category, amount, and optional note. |
| L | List current expenses and display their total. |
| F | Filter by date range, category, or both. |
| S | Save the current list to a JSON file. |
| O | Open a JSON file and replace the current list. |
| C | Export the current list to a CSV file. |
| Q | Quit. Save first to keep your changes. |

Use YYYY-MM-DD for dates. The date limits include both endpoints. Leave a filter blank to skip it. Category matching ignores capitalization.

Use O and enter `expenses.json` to open the included expenses. Open `expenses.csv` in a spreadsheet program. To preserve the included data files, choose a different filename when saving or exporting.

## Project files

- `src/main.py` starts the program.
- `src/console.py` handles the menu, prompts, and output.
- `src/spending_book.py` validates, stores, and filters expenses.
- `src/local_files.py` reads and writes JSON and exports CSV.
