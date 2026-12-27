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
It needs a web browser: run on a computer (for example in VS Code) it only opens the website.

## Tools

Python, Brython (Python for the web). Claude (AI) helped design the website and with the code.
