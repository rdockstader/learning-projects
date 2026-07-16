# 100 Days of Code: Python

My projects and exercises from Angela Yu's [**100 Days of Code: The Complete Python Pro Bootcamp**](https://www.udemy.com/course/100-days-of-code) on Udemy.

Each numbered folder corresponds to a day (or topic) of the course, building from Python fundamentals up to games, GUIs, data analysis, and small applications.

## Getting started

```bash
# Create and activate a virtual environment (Python 3.14)
python -m venv .venv
.venv\Scripts\activate        # Windows (PowerShell)
# source .venv/bin/activate   # macOS / Linux

# Install the third-party packages used across the projects
pip install -r requirements.txt
```

Then run any project directly, e.g.:

```bash
python 007_Hangman/main.py
```

## Dependencies

Most exercises rely only on the Python standard library (`turtle`, `tkinter`,
`random`, `json`, `csv`, `datetime`, etc.). The following third-party packages
are used by some of the projects:

| Package         | Used in                                  |
| --------------- | ---------------------------------------- |
| `art`           | ASCII art banners (Hangman, Calculator…) |
| `colorgram.py`  | Extracting colours from images (Hirst painting) |
| `pandas`        | Data analysis exercises                  |
| `prettytable`   | Formatted console tables                 |
| `pyperclip`     | Clipboard access (Password Manager)      |
| `python-dotenv` | Loading API keys / secrets from `.env` (`000_utils`) |

## Projects

| Day(s) | Folder | Topic |
| ------ | ------ | ----- |
| 1  | `001_ConsolePractice` | Printing, input, string manipulation |
| 2  | `002_DataTypes` | Data types and type conversion |
| 3  | `003_LogicalOperators` | Conditionals and logical operators |
| 4  | `004_Randomization` | Randomisation and lists |
| 5  | `005_LoopsAndThings` | Loops |
| 6  | `006_Funcions` | Functions and code blocks |
| 7  | `007_Hangman` | Hangman game |
| 8  | `008_CeaserCypher` | Caesar cipher |
| 9  | `009_SilentAuction` | Dictionaries — silent auction |
| 10 | `010_Calculator` | Calculator with functions |
| 11 | `011_Blackjack` | Blackjack game |
| 12 | `012_NumberGuessing` | Number guessing game (scope) |
| 13 | `013_Debugging` | Debugging techniques |
| 14 | `014_HigherLower` | Higher Lower game |
| 15 | `015_Coffeemachine` | Coffee machine |
| 16 | `016_ObjectOrientedProgramming` | OOP — coffee machine refactor |
| 17 | `017_classes` | Building classes — quiz game |
| 18 | `018_GUI` | Turtle graphics & GUI (Hirst painting) |
| 19 | `019_userInput` | Event listeners & multiple turtles |
| 20–21 | `020_021_SnakeGame` | Snake game |
| 22 | `022_Pong` | Pong game |
| 23 | `023_TurtleCrossing` | Turtle Crossing game |
| 24 | `024_fileSystems` | Working with files, directories & paths |
| 25 | `025_Pandas` | Data analysis with Pandas |
| 26 | `026_ListComprehension` | List & dictionary comprehension |
| 27 | `027_tkinter` | GUIs with Tkinter |
| 28 | `028_Pomodoro` | Pomodoro timer |
| 29 | `029_passwordManager` | Password manager (Tkinter) |
| 30 | `030_passwordImprovements` | Password manager — error handling & search |

## Notes

- This repo is for learning purposes, following along with the course.
- The password manager exercises save credentials to a local `data.json` file,
  which is **git-ignored** so personal data is never committed.

## Credit

Course by [Dr. Angela Yu](https://www.udemy.com/course/100-days-of-code) — App Brewery.
