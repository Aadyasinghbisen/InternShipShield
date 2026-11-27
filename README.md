# InternMatch – Personalised Internship Recommender

> A Python command-line application that suggests internships matched to a student's skills, branch, location, stipend and time — and warns them about listings that look like scams.

**Course:** Computational Thinking and Programming (2026CSAE100) – Collaborative Problem-Solving Project
**Team Members:**

| Name | Roll No. | Contribution |
|------|----------|--------------|
| _Member 1_ | _xxxx_ | _e.g. Recommendation logic (`recommender.py`)_ |
| _Member 2_ | _xxxx_ | _e.g. Safety check (`safety.py`)_ |
| _Member 3_ | _xxxx_ | _e.g. File handling & dataset (`data_handler.py`, `internships.csv`)_ |
| _Member 4_ | _xxxx_ | _e.g. Menu & user input (`main.py`), README_ |

---

## Problem Statement

First-year students searching for internships face two problems:

1. **Too many irrelevant listings.** Portals show hundreds of internships, and most of them don't match the student's skills, branch, city or availability. Students waste hours scrolling.
2. **Fake offers.** Some listings ask for a "refundable registration fee" or promise very high pay for no work. Students lose money to them.

**InternMatch** solves both. The student enters their needs once, and the program ranks internships by how well they match, explains *why* each one was suggested, and hides listings that show scam signs.

## Objectives

- Collect a student's profile: branch, skills, preferred city, remote preference, minimum stipend and maximum duration.
- Score every internship out of 100 and show the best matches with clear reasons.
- Flag suspicious listings (fees, scam phrases, unrealistic stipends) and keep them out of recommendations.
- Let users browse, search and add internships, with data stored in a CSV file.

## Scope

- Works offline using a sample dataset of 40 internships (`data/internships.csv`).
- Text-based menu interface. No installation of extra libraries needed.
- The data is **sample data created for this project**. The companies are fictional.
- Out of scope: live data from internship websites, user login, applying through the app.

---

## Features

| # | Menu Option | What it does |
|---|-------------|--------------|
| 1 | Create / update profile | Asks for name, branch, skills, city, remote preference, stipend and duration |
| 2 | Get recommendations | Shows the top N internships with a **Match %** and reasons |
| 3 | Browse / search | Lists all internships or filters them by keyword (title, field, skill) |
| 4 | Details & safety check | Full details of one internship plus a red-flag report |
| 5 | Add internship | Adds a new listing and saves it permanently to the CSV file |
| 6 | Exit | Closes the program |

## How the Match Score Works (out of 100)

| Factor | Points | Rule |
|--------|--------|------|
| Skills | 40 | 40 × (skills you have ÷ skills required) |
| Branch | 20 | Internship is open to your branch or to "Any" |
| Location / mode | 15 | Remote and you accept remote, or the city matches (10 if no preference) |
| Stipend | 15 | Meets your minimum (7 if within 30% of it) |
| Duration | 10 | Not longer than the time you can give |

An internship is recommended only if **at least one** of the student's skills matches.

## Safety Check (red flags)

An internship is flagged if it:
- asks the student to **pay any fee**
- contains phrases like *"registration fee"*, *"refundable"*, *"security deposit"* or *"guaranteed earnings"*
- offers ₹20,000 or more for a 1-month role
- requires no skills at all

Labels: **SAFE** (0 flags), **CAUTION** (1 flag), **HIGH RISK** (2+ flags). Flagged listings never appear in recommendations.

---

## Algorithm

```
1. START
2. Load all internships from internships.csv into a list of dictionaries
3. REPEAT
     Show menu and read the user's choice
     IF choice = 1 → read profile details (validate each input)
     IF choice = 2 → FOR each internship:
                         IF it has red flags OR no skill matches → skip it
                         ELSE calculate skill + branch + location + stipend + duration score
                     Sort by score (highest first), display the top N with reasons
     IF choice = 3 → display internships whose title/field/skills contain the keyword
     IF choice = 4 → find internship by ID, display details and red flags
     IF choice = 5 → read new internship details, run safety check, append to CSV
     IF choice = 6 → exit loop
   UNTIL choice = 6
4. STOP
```

## Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Load internships from CSV]
    B --> C[/Show menu and read choice/]
    C -->|1| D[/Enter profile details/] --> C
    C -->|2| E{Profile created?}
    E -->|No| F[Ask user to create profile] --> C
    E -->|Yes| G[For each internship: safety check]
    G --> H{Red flags or no skill match?}
    H -->|Yes| I[Skip listing]
    H -->|No| J[Calculate match score]
    I --> K[Sort by score and show top N with reasons]
    J --> K --> C
    C -->|3| L[Search and list internships] --> C
    C -->|4| M[Show details and safety report] --> C
    C -->|5| N[/Enter new internship/] --> O[Save to CSV] --> C
    C -->|6| P([Stop])
```

---

## Project Structure

```
InternMatch/
├── main.py              # Menu, user input and display (program starts here)
├── recommender.py       # Match-score calculation and ranking
├── safety.py            # Red-flag / scam detection rules
├── data_handler.py      # Reading from and writing to the CSV file
├── data/
│   └── internships.csv  # Sample dataset (40 internships)
├── README.md
└── .gitignore
```

## Python Concepts Used

| Concept | Where |
|---------|-------|
| Variables, data types, type conversion (`int()`) | `data_handler.py` |
| Conditionals (`if / elif / else`) | All files |
| Loops (`while`, `for`) | Menu loop, scoring loop, search |
| Functions with parameters and return values | All files |
| Lists and list comprehensions | Skills matching, `split_list()` |
| Dictionaries | Each internship and the student profile |
| String methods (`lower`, `strip`, `split`, `join`, f-strings) | Input handling, display |
| File handling with the `csv` module | `load_internships()`, `save_internship()` |
| Exception handling (`try / except`) | Number input, file loading |
| Sorting with `lambda` key | `recommend()` |
| Modules and `import` | `main.py` imports the other three files |

---

## How to Run

**Requirement:** Python 3.8 or above. No extra libraries are needed.

```bash
git clone https://github.com/<your-username>/InternMatch.git
cd InternMatch
python main.py
```
(On Mac/Linux, use `python3 main.py` if `python` doesn't work.)

## Sample Input / Output

**Input (Option 1 – Profile):**
```
Your name: Riya Sharma
Your branch: CSE
Your skills, separated by commas: python, sql, excel, git
Preferred city: Pune
Are you okay with remote / work-from-home internships? (y/n): y
Minimum stipend you want per month (Rs, 0 if any): 8000
Maximum duration you can do (in months, 1-12): 3
```

**Output (Option 2 – Recommendations):**
```
=== Top 5 Internships for Riya Sharma ===

#1  Match: 100%
[ 1] Python Developer Intern - CodeNest Labs | Bengaluru (Remote) | Rs 10000/month | 3 month(s) | SAFE
     + Skills matched: python, git, sql
     + Open to your branch
     + Location / work mode suits you
     + Stipend meets your minimum
     + Duration fits your time

#2  Match: 92%
[37] Python Automation Intern - ScriptWorks | Remote (Remote) | Rs 7000/month | 2 month(s) | SAFE
     + Skills matched: python, excel
     + Open to your branch
     + Location / work mode suits you
     + Duration fits your time
...
```

**Output (Option 4 – Safety check on ID 11):**
```
Title       : Work From Home Data Entry
Fee asked   : Rs 880
Safety      : HIGH RISK
WARNING - red flags found:
  ! Asks you to pay a fee of Rs 880
  ! Suspicious phrase in description: 'registration fee'
  ! Suspicious phrase in description: 'refundable'
  ! Unusually high stipend for a 1-month role
Advice: Never pay money to get an internship.
```

## Screenshots

_Add screenshots of your own runs here (menu, recommendations, safety check)._

---

## Future Scope

- Fetch real listings from internship portals.
- Build a graphical (Tkinter) or web (Flask) interface.
- Save student profiles so they don't need to be re-entered.
- Let users report scam listings to improve the safety check.

## Conclusion

InternMatch shows how basic Python concepts (lists, dictionaries, loops, functions and file handling) can solve a real problem for students. Instead of scrolling through hundreds of listings, a student gets a short, ranked list of internships that fit their needs, with clear reasons, and is protected from common internship scams.
