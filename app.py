# Mizan website - all the logic of this page is written in Python.
# It follows the same rules as our program project.py:
# 60% Needs, 25% Entertainment, 15% Savings, and the savings are never spent.

import math
import json
import html

WEBSITE = "https://yznmafa37-dotcom.github.io/mizan/"

# The "browser" module only exists inside the web page (Brython).
# If this file is run on the computer (for example in VS Code), Python starts the website.
try:
    from browser import document, window
except ImportError:
    import os
    import webbrowser
    import http.server

    os.chdir(os.path.dirname(os.path.abspath(__file__)))  # work in the folder of this file
    if not os.path.exists("index.html"):
        print("index.html is not in this folder, so the online website will open:", WEBSITE)
        webbrowser.open(WEBSITE)
        raise SystemExit

    address = "http://localhost:8000/index.html?code=" + os.path.basename(__file__)
    try:
        server = http.server.ThreadingHTTPServer(("localhost", 8000), http.server.SimpleHTTPRequestHandler)
    except OSError:
        print("Mizan is already running. Opening it:", address)
        webbrowser.open(address)
        raise SystemExit

    print("Mizan is running on your computer:", address)
    print("Press Ctrl+C here to stop it.")
    webbrowser.open(address)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Mizan stopped.")
    raise SystemExit


# ---------- The same functions as project.py ----------

def split_salary(salary):
    budget = {
        "Needs": round(salary * 0.60, 2),
        "Entertainment": round(salary * 0.25, 2),
        "Savings": round(salary * 0.15, 2)
    }
    return budget


def months_to_goal(goal, savings):
    # ceil rounds up, so 4.2 months becomes 5 months
    return math.ceil(goal / savings)


def make_purchase(budget, purchases, item_name, price, item_type):
    # Same checks as project.py, but the values come from the form, not input()
    if item_type == "need":
        category = "Needs"
    else:
        category = "Entertainment"

    if price <= budget[category]:
        budget[category] = round(budget[category] - price, 2)
        purchases.append({"item": item_name, "price": price, "category": category})
        return True, "Approved! " + category + " left: " + money(budget[category])
    else:
        return False, "Not enough budget (savings are protected)"


# ---------- What the page remembers ----------

PERCENT = {"Needs": 60, "Entertainment": 25, "Savings": 15}
NOTE = {
    "Needs": "Bills, food, rent and transport",
    "Entertainment": "Outings, games and fun shopping",
    "Savings": "Locked: no purchase can use it",
}
SAMPLE = {
    "salary": 8000,
    "goalAmount": 6000,
    "purchases": [
        {"item": "Groceries", "price": 350, "type": "need"},
        {"item": "Gaming console", "price": 2500, "type": "want"},
        {"item": "Cinema tickets", "price": 60, "type": "want"},
    ],
}

salary = 0.0
goal = 0.0
tries = []          # every purchase the user checked, in order
budget = {}         # money left in each category
purchases = []      # only the approved purchases
last_result = None  # (approved?, message, item, price, type) of the last check


def rebuild():
    # Work the month out again: split the salary, then check each purchase in order
    global budget, purchases, last_result
    budget = split_salary(salary)
    purchases = []
    last_result = None
    for t in tries:
        ok, message = make_purchase(budget, purchases, t["item"], t["price"], t["type"])
        last_result = (ok, message, t["item"], t["price"], t["type"])


def save():
    data = json.dumps({"salary": salary, "goalAmount": goal, "purchases": tries})
    window.mizanSaved = data
    try:
        window.localStorage.setItem("mizan-state", data)
    except Exception:
        pass


def load():
    global salary, goal, tries
    text = getattr(window, "mizanBoot", None)
    if not text:
        try:
            text = window.localStorage.getItem("mizan-state")
        except Exception:
            text = None
    data = SAMPLE
    if text:
        try:
            data = json.loads(text)
        except ValueError:
            data = SAMPLE

    salary = number_or(data.get("salary"), SAMPLE["salary"])
    goal = number_or(data.get("goalAmount"), SAMPLE["goalAmount"])
    tries = []
    for t in data.get("purchases") or []:
        price = number_or(t.get("price"), 0)
        if str(t.get("item", "")).strip() and price > 0 and t.get("type") in ("need", "want"):
            tries.append({"item": str(t["item"]).strip(), "price": price, "type": t["type"]})


def number_or(value, default):
    try:
        value = float(value)
    except (TypeError, ValueError):
        return float(default)
    if value > 0:
        return value
    return float(default)


# ---------- Small helpers for the page ----------

def money(amount):
    if amount == int(amount):
        return f"{int(amount):,} SAR"
    return f"{amount:,.2f} SAR"


def plain(amount):
    # 8000.0 -> "8000" for the input boxes
    if amount == int(amount):
        return str(int(amount))
    return str(amount)


def element(element_id):
    return document[element_id]


def read_number(element_id):
    try:
        return float(element(element_id).value)
    except ValueError:
        return None


def show_message(element_id, ok, title, text=""):
    box = element(element_id)
    box.className = "msg show " + ("ok" if ok else "bad")
    box.innerHTML = "<strong>" + html.escape(title) + "</strong>" + html.escape(text)


def hide_message(element_id):
    element(element_id).className = "msg"


# ---------- Drawing each part of the page ----------

def show_budget():
    start = split_salary(salary)
    bar = ""
    rows = ""
    for category in start:
        key = category.lower()
        bar += f'<i class="{key}" style="width:{PERCENT[category]}%"></i>'
        rows += (
            f'<div class="cat"><span class="dot {key}"></span>'
            f'<span><b>{category}</b> <em>{PERCENT[category]}%</em><small>{NOTE[category]}</small></span>'
            f'<span class="amt">{money(start[category])}</span></div>'
        )
    element("split-salary").textContent = money(salary)
    element("split-bar").innerHTML = bar
    element("split-rows").innerHTML = rows


def show_goal():
    savings = budget["Savings"]
    months = months_to_goal(goal, savings)
    element("g-months").textContent = str(months)
    element("g-word").textContent = "month" if months == 1 else "months"
    exact = goal / savings
    if exact == months:
        element("g-sum").textContent = money(goal) + " ÷ " + money(savings) + " a month = exactly " + str(months)
    else:
        element("g-sum").textContent = (
            money(goal) + " ÷ " + money(savings) + " a month = "
            + f"{exact:.2f}" + ", rounded up to " + str(months)
        )
    if months > 12:
        shown = list(range(1, 11)) + [months]
    else:
        shown = list(range(1, months + 1))
    rows = ""
    for month in shown:
        saved = savings * month
        width = min(saved / goal, 1) * 100
        if month == months and months > 12:
            rows += '<div class="gap">…</div>'
        done = " done" if saved >= goal else ""
        rows += (
            f'<div class="mrow{done}"><span>Month {month}</span>'
            f'<span class="track"><i style="width:{width:.1f}%"></i></span>'
            f'<b>{money(round(saved, 2))}</b></div>'
        )
    element("g-rows").innerHTML = rows


def show_purchases():
    start = split_salary(salary)
    rows = ""
    for category in budget:
        key = category.lower()
        width = budget[category] / start[category] * 100
        lock = ' <span class="lockword">locked</span>' if category == "Savings" else ""
        rows += (
            f'<div class="left"><div class="line"><b>{category}{lock}</b>'
            f'<span>{money(budget[category])} of {money(start[category])}</span></div>'
            f'<div class="track"><i class="{key}" style="width:{width:.1f}%"></i></div></div>'
        )
    element("p-left").innerHTML = rows

    if last_result is None:
        hide_message("m-buy")
    else:
        ok, message, item, price, item_type = last_result
        detail = item + " · " + money(price) + " · " + item_type
        if ok:
            show_message("m-buy", True, message, detail)
        else:
            show_message("m-buy", False, message, detail)


def show_summary():
    spent = 0
    for p in purchases:
        spent += p["price"]
    tiles = [
        ("Salary", money(salary)),
        ("Spent", money(round(spent, 2))),
        ("Savings kept", money(budget["Savings"])),
        ("Purchases made", str(len(purchases))),
    ]
    html_tiles = ""
    for label, value in tiles:
        html_tiles += f'<div class="tot"><span>{label}</span><b>{value}</b></div>'
    element("s-tiles").innerHTML = html_tiles

    if purchases:
        items = ""
        for p in purchases:
            items += (
                f'<li><span class="nm">{html.escape(p["item"])}</span>'
                f'<span class="pr">{money(p["price"])}</span>'
                f'<span class="meta">from {p["category"]}</span></li>'
            )
    else:
        items = '<li class="empty">No purchases yet. Add one above.</li>'
    element("s-items").innerHTML = items

    left = ""
    for category in budget:
        left += f'<div class="cat"><span class="dot {category.lower()}"></span><b>{category}</b><span class="amt">{money(budget[category])}</span></div>'
    element("s-left").innerHTML = left


def show_all():
    show_budget()
    show_goal()
    show_purchases()
    show_summary()


# ---------- What happens when the user clicks ----------

def on_salary(event):
    global salary
    event.preventDefault()
    value = read_number("salary")
    if value is None or value <= 0:
        show_message("m-salary", False, "Invalid salary, please try again")
        return
    hide_message("m-salary")
    salary = value
    rebuild()
    save()
    show_all()


def on_goal(event):
    global goal
    event.preventDefault()
    value = read_number("goal-amount")
    if value is None or value <= 0:
        show_message("m-goal", False, "Please enter a goal greater than 0")
        return
    hide_message("m-goal")
    goal = value
    save()
    show_goal()


def on_buy(event):
    global last_result
    event.preventDefault()
    item_name = element("item").value.strip()
    price = read_number("price")
    item_type = document.select_one("input[name=type]:checked").value
    if item_name == "":
        show_message("m-buy", False, "Please type the item name")
        return
    if price is None or price <= 0:
        show_message("m-buy", False, "Please type a price greater than 0")
        return

    tries.append({"item": item_name, "price": price, "type": item_type})
    ok, message = make_purchase(budget, purchases, item_name, price, item_type)
    last_result = (ok, message, item_name, price, item_type)
    if ok:
        element("item").value = ""
        element("price").value = ""
    save()
    show_purchases()
    show_summary()


def on_new_month(event):
    global tries
    tries = []
    rebuild()
    save()
    show_all()


def bind(element_id, event_name, handler):
    element(element_id).bind(event_name, handler)


# ---------- Start ----------

load()
rebuild()
save()
element("salary").value = plain(salary)
element("goal-amount").value = plain(goal)
show_all()

bind("f-salary", "submit", on_salary)
bind("f-goal", "submit", on_goal)
bind("f-buy", "submit", on_buy)
bind("new-month", "click", on_new_month)

# tell the page that Python is ready
window.mizanStarted()
