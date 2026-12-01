# Expense Tracker

A Python console program for entering, printing, and saving expenses. It uses Python 3.7 or newer and comes with everything it needs.

From this folder, run `python src/main.py`. If your computer uses `python3`, run `python3 src/main.py`.

| File | Job |
| --- | --- |
| `src/main.py` | Starts the program. |
| `src/tracker.py` | Shows the choices and calls the right function. |
| `src/records.py` | Enters, prints, and filters expenses. |
| `src/storage.py` | Saves and opens JSON files and exports CSV. |

Choose **1** to add an expense and **2** to print the current list. Enter dates as `YYYY-MM-DD` and amounts such as `12.50`. The note is optional.

Choose **3** to filter. Leave a field blank to skip that limit. You can filter by category, either date, or both dates and a category together. The date limits include the days you enter. Category matching ignores capital letters.

Choose **4** and enter a filename such as `expenses.json` to save. Choose **5** and enter the same filename to reopen it. Opening a file replaces the current list, so save any changes first. Saving to an existing filename replaces that file.

Choose **6** and enter a filename such as `expenses.csv` to export the full list. Open that file in Excel. Choose **7** to exit. The program starts with an empty list each time.
