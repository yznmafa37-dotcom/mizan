# Mizan: Smart Salary Budget Planner

A Python Capstone Project (Python Programming and Computational Thinking).

**Website:** https://yznmafa37-dotcom.github.io/mizan/

Mizan splits a monthly salary with the 60 / 25 / 15 rule:

| Category | Share | Used for |
|---|---|---|
| Needs | 60% | bills, food, rent and transport |
| Entertainment | 25% | outings, games and fun shopping |
| Savings | 15% | locked: no purchase can use it |

- A **need** is paid from Needs and a **want** from Entertainment.
- A purchase is blocked if its price is more than what is left in that category.
- **Savings goal planner:** months = goal ÷ monthly savings, rounded up.

## Files

| File | What it is |
|---|---|
| `app.py` | All the logic of the website, written in Python |
| `index.html` | The page: layout and design. It loads Python in the browser with [Brython](https://brython.info) and runs `app.py` |

`app.py` uses the same rules and functions (`split_salary()`, `months_to_goal()`) as our terminal program `project.py`.

## Run it on your computer

1. Put `index.html` and `app.py` in the same folder (`app.py` can have another name, for example `front_End.py`).
2. Run the Python file: `python app.py` (or press Run in VS Code).
3. Python starts a small web server and opens the website at `http://localhost:8000` in your browser.
   The page runs the Python file from your folder, so a change in the file shows after you reload the page.
4. Press `Ctrl+C` in the terminal to stop it.

Brython is loaded from the internet, so the computer needs a connection.

## Tools

Python, Brython (Python for the web). Claude (AI) helped design the website and with the code.
