"""
data_handler.py
Reads and writes internship records from/to the CSV file.

Python concepts used: file handling, csv module, dictionaries, lists,
exception handling (try / except), string methods.
"""

import csv
import os

# Path of the data file (works no matter which folder you run the program from)
DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "internships.csv")

FIELDNAMES = ["id", "title", "company", "field", "branch", "skills", "location",
              "mode", "stipend", "duration_months", "fee", "description"]


def split_list(text):
    """Turn 'python;git;sql' into ['python', 'git', 'sql'] (lower-case, no spaces)."""
    return [item.strip().lower() for item in text.split(";") if item.strip() != ""]


def load_internships():
    """Read every row of the CSV file and return a list of dictionaries."""
    internships = []
    try:
        with open(DATA_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                # Convert text columns into the correct data types
                row["id"] = int(row["id"])
                row["stipend"] = int(row["stipend"])
                row["duration_months"] = int(row["duration_months"])
                row["fee"] = int(row["fee"])
                row["skills"] = split_list(row["skills"])
                row["branch"] = split_list(row["branch"])
                internships.append(row)
    except FileNotFoundError:
        print("Error: data file not found at", DATA_FILE)
    except (ValueError, KeyError) as error:
        print("Error: the data file has a badly formatted row ->", error)
    return internships


def get_next_id(internships):
    """Return the next free ID number."""
    if len(internships) == 0:
        return 1
    return max(item["id"] for item in internships) + 1


def save_internship(new_item):
    """Append one new internship (a dictionary) to the end of the CSV file."""
    row = dict(new_item)
    # Lists must be joined back into 'a;b;c' text before saving
    row["skills"] = ";".join(new_item["skills"])
    row["branch"] = ";".join(new_item["branch"])
    with open(DATA_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writerow(row)
