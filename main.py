"""
InternMatch - Personalised Internship Recommender
Main program: shows the menu and talks to the user.

Run with:   python main.py

Python concepts used: while loop, functions, input/output, dictionaries,
lists, conditionals, exception handling, importing our own modules.
"""

from data_handler import load_internships, save_internship, get_next_id, split_list
from recommender import recommend
from safety import check_safety, safety_label

BRANCHES = ["CSE", "IT", "AI-ML", "ECE", "EEE", "Mechanical", "Civil", "Other"]
LINE = "-" * 60


# ---------------------------------------------------------------
# Small helper functions for safe input
# ---------------------------------------------------------------
def ask_text(message, allow_empty=False):
    """Keep asking until the user types something (unless empty is allowed)."""
    while True:
        value = input(message).strip()
        if value != "" or allow_empty:
            return value
        print("  Please enter a value.")


def ask_number(message, minimum=0, maximum=1000000):
    """Keep asking until the user types a whole number in the allowed range."""
    while True:
        value = input(message).strip()
        try:
            number = int(value)
            if minimum <= number <= maximum:
                return number
            print("  Enter a number between", minimum, "and", maximum)
        except ValueError:
            print("  That is not a valid number. Try again.")


def ask_yes_no(message):
    """Return True for y/yes and False for n/no."""
    while True:
        value = input(message + " (y/n): ").strip().lower()
        if value in ["y", "yes"]:
            return True
        if value in ["n", "no"]:
            return False
        print("  Please type y or n.")


# ---------------------------------------------------------------
# Display functions
# ---------------------------------------------------------------
def show_internship(item, short=True):
    """Print one internship. short=True prints a one-line summary."""
    label = safety_label(item)
    if short:
        print(f"[{item['id']:>2}] {item['title']} - {item['company']} | "
              f"{item['location']} ({item['mode']}) | Rs {item['stipend']}/month | "
              f"{item['duration_months']} month(s) | {label}")
    else:
        print(LINE)
        print("ID          :", item["id"])
        print("Title       :", item["title"])
        print("Company     :", item["company"])
        print("Field       :", item["field"])
        print("Branches    :", ", ".join(item["branch"]))
        print("Skills      :", ", ".join(item["skills"]))
        print("Location    :", item["location"], "(" + item["mode"] + ")")
        print("Stipend     : Rs", item["stipend"], "per month")
        print("Duration    :", item["duration_months"], "month(s)")
        print("Fee asked   : Rs", item["fee"])
        print("Description :", item["description"])
        print("Safety      :", label)
        print(LINE)


# ---------------------------------------------------------------
# Menu options
# ---------------------------------------------------------------
def create_profile():
    """Option 1: collect the student's needs and return them as a dictionary."""
    print("\n=== Create Your Profile ===")
    name = ask_text("Your name: ")

    print("Branches:", ", ".join(BRANCHES))
    valid_branches = [b.lower() for b in BRANCHES]
    while True:
        branch = ask_text("Your branch: ").lower()
        if branch in valid_branches:
            break
        print("  Please choose one of:", ", ".join(BRANCHES))

    skills_text = ask_text("Your skills, separated by commas (e.g. python, excel, canva): ")
    skills = split_list(skills_text.replace(",", ";"))

    location = ask_text("Preferred city (press Enter for no preference): ", allow_empty=True).lower()
    remote_ok = ask_yes_no("Are you okay with remote / work-from-home internships?")
    min_stipend = ask_number("Minimum stipend you want per month (Rs, 0 if any): ", 0, 100000)
    max_duration = ask_number("Maximum duration you can do (in months, 1-12): ", 1, 12)

    profile = {
        "name": name,
        "branch": branch,
        "skills": skills,
        "location": location,
        "remote_ok": remote_ok,
        "min_stipend": min_stipend,
        "max_duration": max_duration,
    }
    print(f"\nProfile saved for {name}! Choose option 2 to see your matches.")
    return profile


def show_recommendations(profile, internships):
    """Option 2: print the top matching internships with reasons."""
    if profile is None:
        print("\nPlease create your profile first (option 1).")
        return

    count = ask_number("How many recommendations do you want? (1-10): ", 1, 10)
    results = recommend(profile, internships, top_n=count, hide_unsafe=True)

    print(f"\n=== Top {len(results)} Internships for {profile['name']} ===")
    if len(results) == 0:
        print("No matching internships found. Try adding more skills or lowering the stipend.")
        return

    rank = 1
    for result in results:
        item = result["internship"]
        print(f"\n#{rank}  Match: {result['score']}%")
        show_internship(item)
        for reason in result["reasons"]:
            print("     +", reason)
        rank += 1
    print("\n(Listings with safety red flags are hidden from recommendations.)")


def browse_internships(internships):
    """Option 3: list all internships, optionally filtered by a keyword."""
    keyword = ask_text("\nSearch keyword (title / field / skill), or Enter to show all: ",
                       allow_empty=True).lower()
    found = 0
    print()
    for item in internships:
        searchable = (item["title"] + " " + item["field"] + " " + " ".join(item["skills"])).lower()
        if keyword == "" or keyword in searchable:
            show_internship(item)
            found += 1
    print(f"\n{found} internship(s) found.")


def view_details_and_safety(internships):
    """Option 4: show full details and the safety report for one internship."""
    wanted_id = ask_number("\nEnter internship ID: ", 1, 100000)
    for item in internships:
        if item["id"] == wanted_id:
            show_internship(item, short=False)
            warnings = check_safety(item)
            if len(warnings) == 0:
                print("No red flags found. Still, always verify the company before applying.")
            else:
                print("WARNING - red flags found:")
                for w in warnings:
                    print("  !", w)
                print("Advice: Never pay money to get an internship.")
            return
    print("No internship found with ID", wanted_id)


def add_internship(internships):
    """Option 5: let the user add a new listing and save it to the CSV file."""
    print("\n=== Add a New Internship ===")
    new_item = {
        "id": get_next_id(internships),
        "title": ask_text("Title: "),
        "company": ask_text("Company: "),
        "field": ask_text("Field (e.g. Web Development): "),
        "branch": split_list(ask_text("Eligible branches, comma separated (or Any): ").replace(",", ";")),
        "skills": split_list(ask_text("Required skills, comma separated: ").replace(",", ";")),
        "location": ask_text("City (or Remote): "),
        "mode": ask_text("Mode (Remote / Onsite / Hybrid): ").capitalize(),
        "stipend": ask_number("Stipend per month (Rs): ", 0, 500000),
        "duration_months": ask_number("Duration in months: ", 1, 24),
        "fee": ask_number("Fee asked from student (Rs, 0 if none): ", 0, 100000),
        "description": ask_text("Short description: ").replace(",", " "),
    }

    warnings = check_safety(new_item)
    if warnings:
        print("\nNote: this listing has red flags and will be hidden from recommendations:")
        for w in warnings:
            print("  !", w)

    save_internship(new_item)
    internships.append(new_item)
    print(f"Internship saved with ID {new_item['id']}.")


# ---------------------------------------------------------------
# Main program
# ---------------------------------------------------------------
def main():
    internships = load_internships()
    profile = None

    print("=" * 60)
    print("      InternMatch - Find Internships Made For You")
    print("=" * 60)
    print(f"Loaded {len(internships)} internships.")

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Create / update my profile")
        print("2. Get my recommended internships")
        print("3. Browse / search all internships")
        print("4. View internship details & safety check")
        print("5. Add a new internship")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            profile = create_profile()
        elif choice == "2":
            show_recommendations(profile, internships)
        elif choice == "3":
            browse_internships(internships)
        elif choice == "4":
            view_details_and_safety(internships)
        elif choice == "5":
            add_internship(internships)
        elif choice == "6":
            print("\nThank you for using InternMatch. All the best!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        # User pressed Ctrl+C or Ctrl+D - exit politely instead of showing an error
        print("\n\nProgram closed. Goodbye!")
