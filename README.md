# 🎯 InternMatch – Personalised Internship Recommender

> Find internships that match your skills, avoid fake opportunities, and make smarter career decisions!

**InternMatch** is a Python-based internship recommendation system that helps students discover suitable internship opportunities based on their skills, academic branch, preferred location, stipend expectations, and availability. It also includes a safety-check mechanism to identify suspicious internship listings and protect students from potential scams.

---

## 📌 Problem Statement

Students often face two major challenges while searching for internships:

- **Irrelevant opportunities:** Many internship listings do not match students' skills, academic backgrounds, or preferences.
- **Fraudulent listings:** Fake internship offers may demand registration fees, security deposits, or promise unrealistic earnings.

InternMatch addresses these problems by providing personalised recommendations and automatically identifying suspicious listings.

## ✨ Key Features

- 👤 **Student Profile Creation:** Enter your name, branch, skills, preferred city, stipend, and availability.
- 🎯 **Smart Recommendations:** Get ranked internship recommendations based on your profile.
- 📊 **Match Percentage:** Every recommendation includes a score out of 100.
- 🔍 **Internship Search:** Search listings using keywords such as job title, field, or required skills.
- 🛡️ **Scam Detection:** Identify suspicious internships using predefined safety rules.
- 📋 **Detailed Information:** View company details, eligibility, stipend, duration, and safety reports.
- ➕ **Add Internships:** Add new internship opportunities to the dataset.
- 💾 **CSV Data Storage:** Save and manage internship information using CSV files.

## ⚙️ How It Works

InternMatch uses a weighted scoring algorithm to calculate how suitable an internship is for a student.

### Recommendation Scoring System

| Criteria | Maximum Points |
|---|---:|
| Skills Match | 40 |
| Academic Branch | 20 |
| Location / Work Mode | 15 |
| Stipend Preference | 15 |
| Internship Duration | 10 |
| **Total** | **100** |

Internships are ranked according to their scores, and only opportunities matching at least one of the student's skills are considered.

### 🛡️ Internship Safety Detection

The application checks internship listings for common warning signs:

- Registration fees or security deposits.
- Suspicious phrases such as "guaranteed earnings" and "refundable".
- Unusually high stipends for short-duration roles.
- Opportunities requiring no skills at all.

**Safety Categories:**

| Category | Meaning |
|---|---|
| SAFE | No predefined warning signs detected |
| CAUTION | One warning sign detected |
| HIGH RISK | Two or more warning signs detected |

Listings with detected red flags are excluded from recommendations.

*Note: This is a rule-based safety checker, not a guarantee that a listing is genuine.*

## 🖥️ Technologies Used

- Python 3
- CSV (Comma-Separated Values)
- Python Standard Library
- Command-Line Interface (CLI)

No external Python libraries are required.

## 📂 Project Structure

```text
InternMatch/
│
├── main.py
│
├── recommender.py
│
├── safety.py
│
├── data_handler.py
│
├── data/
│   └── internships.csv
│
├── README.md
│
└── .gitignore
```

### File Description

| File | Purpose |
|---|---|
| `main.py` | Main application, menu, and user interaction |
| `recommender.py` | Calculates match scores and ranks internships |
| `safety.py` | Detects suspicious internship listings |
| `data_handler.py` | Handles CSV reading and writing |
| `internships.csv` | Contains the sample internship dataset |
| `.gitignore` | Excludes unnecessary files from Git |

## 🚀 Getting Started

Follow these steps to run InternMatch on your computer.

### Prerequisites

- Python 3.8 or above
- Git (optional, for cloning the repository)
- VS Code or any Python-supported code editor

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/InternMatch.git
```

### 2. Navigate to the Project Folder

```bash
cd InternMatch
```

### 3. Run the Application

```bash
python main.py
```

For macOS/Linux, if the above command does not work:

```bash
python3 main.py
```

## 📋 Application Menu

When you run the program, you will see the following menu:

```text
========== MAIN MENU ==========

1. Create / update my profile
2. Get my recommended internships
3. Browse / search all internships
4. View internship details & safety check
5. Add a new internship
6. Exit

Enter your choice (1-6):
```

Select an option to explore the application's features.

## 🧪 Sample Output

Example of a personalised internship recommendation:

```text
=== Top Internships for Riya Sharma ===

#1 Match: 100%

Python Developer Intern - CodeNest Labs
Bengaluru (Remote)
Rs 10000/month
3 months
Safety: SAFE

+ Skills matched: python, git, sql
+ Open to your branch
+ Location / work mode suits you
+ Stipend meets your minimum
+ Duration fits your time
```

## 📚 Python Concepts Implemented

This project demonstrates the practical application of fundamental Python concepts:

- Variables and data types
- Conditional statements
- Loops (`for` and `while`)
- Functions and return values
- Lists and dictionaries
- String manipulation
- File handling
- CSV module
- Exception handling
- Sorting and lambda functions
- Modular
