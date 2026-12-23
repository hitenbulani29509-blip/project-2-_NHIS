
import tkinter as tk
from tkinter import ttk, messagebox
import math
import ast
import operator
import calendar
from datetime import datetime, date, timedelta



# APPLICATION SETTINGS


root = tk.Tk()
root.title("Ultimate Calculator 2.0")
root.geometry("1100x780")
root.minsize(950, 680)
root.configure(bg="#11111b")

BG = "#11111b"
PANEL = "#1c1c2b"
DISPLAY = "#25253a"
BUTTON = "#303047"
PURPLE = "#805ad5"
BLUE = "#3182ce"
GREEN = "#38a169"
RED = "#e05263"
WHITE = "#ffffff"
GREY = "#a0a0b5"

degree_mode = True



# SAFE MATHEMATICAL CALCULATOR
 

def calculate_expression(expression):

    functions = {
        "sqrt": math.sqrt,
        "cbrt": lambda x: math.copysign(abs(x) ** (1/3), x),
        "sin": lambda x: math.sin(math.radians(x)) if degree_mode else math.sin(x),
        "cos": lambda x: math.cos(math.radians(x)) if degree_mode else math.cos(x),
        "tan": lambda x: math.tan(math.radians(x)) if degree_mode else math.tan(x),
        "asin": lambda x: math.degrees(math.asin(x)) if degree_mode else math.asin(x),
        "acos": lambda x: math.degrees(math.acos(x)) if degree_mode else math.acos(x),
        "atan": lambda x: math.degrees(math.atan(x)) if degree_mode else math.atan(x),
        "log": math.log10,
        "ln": math.log,
        "abs": abs,
        "factorial": math.factorial,
        "exp": math.exp
    }

    constants = {
        "pi": math.pi,
        "e": math.e,
        "tau": math.tau
    }

    operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod
    }

    def evaluate(node):

        if isinstance(node, ast.Expression):
            return evaluate(node.body)

        if isinstance(node, ast.Constant):
            if isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
                return node.value
            raise ValueError("Invalid number")

        if isinstance(node, ast.Name):
            if node.id in constants:
                return constants[node.id]
            raise ValueError("Unknown constant")

        if isinstance(node, ast.BinOp):
            operation = operators.get(type(node.op))

            if operation is None:
                raise ValueError("Invalid operator")

            left = evaluate(node.left)
            right = evaluate(node.right)

            if isinstance(node.op, ast.Pow) and abs(right) > 1000:
                raise ValueError("Power too large")

            return operation(left, right)

        if isinstance(node, ast.UnaryOp):
            if isinstance(node.op, ast.USub):
                return -evaluate(node.operand)

            if isinstance(node.op, ast.UAdd):
                return evaluate(node.operand)

            raise ValueError("Invalid operation")

        if isinstance(node, ast.Call):

            if not isinstance(node.func, ast.Name):
                raise ValueError("Invalid function")

            name = node.func.id

            if name not in functions:
                raise ValueError("Unknown function")

            if node.keywords or len(node.args) != 1:
                raise ValueError("One argument required")

            return functions[name](evaluate(node.args[0]))

        raise ValueError("Invalid expression")

    tree = ast.parse(expression, mode="eval")

    return evaluate(tree)


def format_result(value):

    if isinstance(value, float) and value.is_integer():
        return str(int(value))

    return str(value)



# HEADER


header = tk.Frame(root, bg=BG)
header.pack(fill="x", padx=25, pady=15)

tk.Label(
    header,
    text="ULTIMATE CALCULATOR",
    font=("Segoe UI", 24, "bold"),
    bg=BG,
    fg=WHITE
).pack(side="left")

tk.Label(
    header,
    text="VERSION 2.0",
    font=("Segoe UI", 11, "bold"),
    bg=BG,
    fg=PURPLE
).pack(side="right", pady=10)



# NOTEBOOK DESIGN


style = ttk.Style()
style.theme_use("clam")

style.configure(
    "TNotebook",
    background=BG,
    borderwidth=0
)

style.configure(
    "TNotebook.Tab",
    background=PANEL,
    foreground=WHITE,
    padding=[18, 12],
    font=("Segoe UI", 10, "bold")
)

style.map(
    "TNotebook.Tab",
    background=[("selected", PURPLE)],
    foreground=[("selected", WHITE)]
)

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=20, pady=10)


# 1. STANDARD CALCULATOR


standard_tab = tk.Frame(notebook, bg=BG)
notebook.add(standard_tab, text="  Standard  ")

standard_display = tk.Entry(
    standard_tab,
    font=("Segoe UI", 28),
    bg=DISPLAY,
    fg=WHITE,
    insertbackground=WHITE,
    bd=0,
    justify="right"
)

standard_display.pack(fill="x", padx=25, pady=25, ipady=18)


def standard_click(value):

    if value == "C":
        standard_display.delete(0, tk.END)

    elif value == "DEL":
        current = standard_display.get()
        standard_display.delete(0, tk.END)
        standard_display.insert(0, current[:-1])

    elif value == "=":

        try:
            expression = standard_display.get()
            result = calculate_expression(expression)

            standard_display.delete(0, tk.END)
            standard_display.insert(0, format_result(result))

        except Exception:
            standard_display.delete(0, tk.END)
            standard_display.insert(0, "Error")

    elif value == "√":
        standard_display.insert(tk.END, "sqrt(")

    elif value == "x²":
        standard_display.insert(tk.END, "**2")

    elif value == "%":
        standard_display.insert(tk.END, "/100")

    else:
        standard_display.insert(tk.END, value)


standard_buttons = [
    ["C", "DEL", "%", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["√", "0", ".", "x²"],
    ["(", ")", "=", "EXIT"]
]

standard_frame = tk.Frame(standard_tab, bg=BG)
standard_frame.pack(fill="both", expand=True, padx=25, pady=5)

for r, row in enumerate(standard_buttons):

    for c, value in enumerate(row):

        if value == "=":
            colour = GREEN
        elif value in ["C", "DEL", "EXIT"]:
            colour = RED
        elif value in ["+", "-", "*", "/", "%"]:
            colour = PURPLE
        else:
            colour = BUTTON

        tk.Button(
            standard_frame,
            text=value,
            font=("Segoe UI", 15, "bold"),
            bg=colour,
            fg=WHITE,
            activebackground=BLUE,
            bd=0,
            cursor="hand2",
            command=lambda v=value: (
                root.destroy() if v == "EXIT"
                else standard_click(v)
            )
        ).grid(
            row=r,
            column=c,
            padx=5,
            pady=5,
            sticky="nsew"
        )

for r in range(6):
    standard_frame.rowconfigure(r, weight=1)

for c in range(4):
    standard_frame.columnconfigure(c, weight=1)



# 2. SCIENTIFIC CALCULATOR


scientific_tab = tk.Frame(notebook, bg=BG)
notebook.add(scientific_tab, text="  Scientific  ")

tk.Label(
    scientific_tab,
    text="SCIENTIFIC CALCULATOR",
    font=("Segoe UI", 18, "bold"),
    bg=BG,
    fg=WHITE
).pack(pady=12)

scientific_display = tk.Entry(
    scientific_tab,
    font=("Segoe UI", 24),
    bg=DISPLAY,
    fg=WHITE,
    insertbackground=WHITE,
    bd=0,
    justify="right"
)

scientific_display.pack(fill="x", padx=20, pady=12, ipady=12)


def toggle_angle():

    global degree_mode

    degree_mode = not degree_mode

    angle_button.config(
        text="DEG" if degree_mode else "RAD"
    )


def scientific_click(value):

    if value == "C":
        scientific_display.delete(0, tk.END)

    elif value == "DEL":
        current = scientific_display.get()
        scientific_display.delete(0, tk.END)
        scientific_display.insert(0, current[:-1])

    elif value == "=":

        try:
            result = calculate_expression(scientific_display.get())

            scientific_display.delete(0, tk.END)
            scientific_display.insert(0, format_result(result))

        except Exception:
            scientific_display.delete(0, tk.END)
            scientific_display.insert(0, "Error")

    elif value == "DEG/RAD":
        toggle_angle()

    elif value == "^":
        scientific_display.insert(tk.END, "**")

    elif value == "x²":
        scientific_display.insert(tk.END, "**2")

    elif value == "x³":
        scientific_display.insert(tk.END, "**3")

    else:
        scientific_display.insert(tk.END, value)


scientific_buttons = [
    ["sin(", "cos(", "tan(", "asin(", "acos(", "atan("],
    ["log(", "ln(", "sqrt(", "cbrt(", "factorial(", "abs("],
    ["7", "8", "9", "/", "pi", "e"],
    ["4", "5", "6", "*", "^", "tau"],
    ["1", "2", "3", "-", "x²", "x³"],
    ["0", ".", "(", ")", "+", "C"],
    ["DEG/RAD", "DEL", "=", "exp("]
]

scientific_frame = tk.Frame(scientific_tab, bg=BG)
scientific_frame.pack(fill="both", expand=True, padx=20, pady=5)

for r, row in enumerate(scientific_buttons):

    for c, value in enumerate(row):

        if value == "=":
            colour = GREEN
        elif value in ["C", "DEL"]:
            colour = RED
        elif value == "DEG/RAD":
            colour = BLUE
        elif value in ["+", "-", "*", "/", "^"]:
            colour = PURPLE
        else:
            colour = BUTTON

        btn = tk.Button(
            scientific_frame,
            text=value,
            font=("Segoe UI", 10, "bold"),
            bg=colour,
            fg=WHITE,
            activebackground=BLUE,
            bd=0,
            cursor="hand2",
            command=lambda v=value: scientific_click(v)
        )

        btn.grid(
            row=r,
            column=c,
            padx=4,
            pady=4,
            sticky="nsew"
        )

for r in range(7):
    scientific_frame.rowconfigure(r, weight=1)

for c in range(6):
    scientific_frame.columnconfigure(c, weight=1)

angle_button = [
    widget
    for widget in scientific_frame.winfo_children()
    if isinstance(widget, tk.Button) and widget["text"] == "DEG/RAD"
][0]

# Set initial angle label
angle_button.config(text="DEG")



# 3. PROGRAMMER CALCULATOR


programmer_tab = tk.Frame(notebook, bg=BG)
notebook.add(programmer_tab, text="  Programmer  ")

tk.Label(
    programmer_tab,
    text="PROGRAMMER CALCULATOR",
    font=("Segoe UI", 20, "bold"),
    bg=BG,
    fg=WHITE
).pack(pady=20)

tk.Label(
    programmer_tab,
    text="Enter two integers",
    font=("Segoe UI", 11),
    bg=BG,
    fg=GREY
).pack()

program_frame = tk.Frame(programmer_tab, bg=BG)
program_frame.pack(pady=15)

program_input1 = tk.Entry(
    program_frame,
    font=("Segoe UI", 16),
    bg=DISPLAY,
    fg=WHITE,
    insertbackground=WHITE,
    bd=0,
    width=18,
    justify="center"
)
program_input1.pack(side="left", padx=8, ipady=10)

program_input2 = tk.Entry(
    program_frame,
    font=("Segoe UI", 16),
    bg=DISPLAY,
    fg=WHITE,
    insertbackground=WHITE,
    bd=0,
    width=18,
    justify="center"
)
program_input2.pack(side="left", padx=8, ipady=10)


def get_integer(entry):

    return int(entry.get().strip(), 0)


programmer_output = tk.Label(
    programmer_tab,
    text="Results will appear here.",
    font=("Consolas", 13),
    bg=PANEL,
    fg=WHITE,
    justify="left",
    padx=25,
    pady=20
)

programmer_output.pack(fill="x", padx=70, pady=20)


def convert_bases():

    try:

        number = get_integer(program_input1)

        programmer_output.config(
            text=(
                f"DECIMAL       : {number}\n\n"
                f"BINARY        : {bin(number)}\n\n"
                f"OCTAL         : {oct(number)}\n\n"
                f"HEXADECIMAL   : {hex(number)}"
            )
        )

    except ValueError:

        messagebox.showerror(
            "Invalid Input",
            "Enter a valid integer."
        )


def bitwise(operation):

    try:

        a = get_integer(program_input1)
        b = get_integer(program_input2)

        if operation == "AND":
            result = a & b

        elif operation == "OR":
            result = a | b

        elif operation == "XOR":
            result = a ^ b

        elif operation == "NOT":
            result = ~a

        elif operation == "LEFT SHIFT":
            result = a << b

        elif operation == "RIGHT SHIFT":
            result = a >> b

        programmer_output.config(
            text=(
                f"OPERATION : {operation}\n\n"
                f"RESULT    : {result}\n\n"
                f"BINARY    : {bin(result)}\n\n"
                f"HEXADECIMAL: {hex(result)}"
            )
        )

    except (ValueError, OverflowError):

        messagebox.showerror(
            "Error",
            "Enter valid integers. Shift count must be non-negative."
        )


programmer_buttons = [
    ("CONVERT BASES", convert_bases),
    ("AND", lambda: bitwise("AND")),
    ("OR", lambda: bitwise("OR")),
    ("XOR", lambda: bitwise("XOR")),
    ("NOT (A)", lambda: bitwise("NOT")),
    ("LEFT SHIFT", lambda: bitwise("LEFT SHIFT")),
    ("RIGHT SHIFT", lambda: bitwise("RIGHT SHIFT"))
]

for label, command in programmer_buttons:

    tk.Button(
        programmer_tab,
        text=label,
        font=("Segoe UI", 10, "bold"),
        bg=PURPLE,
        fg=WHITE,
        bd=0,
        padx=15,
        pady=12,
        cursor="hand2",
        command=command
    ).pack(pady=4)



# 4. DATE & TIME CALCULATOR

date_tab = tk.Frame(notebook, bg=BG)
notebook.add(date_tab, text="  Date & Time  ")

tk.Label(
    date_tab,
    text="DATE & TIME CALCULATOR",
    font=("Segoe UI", 20, "bold"),
    bg=BG,
    fg=WHITE
).pack(pady=10)

clock_label = tk.Label(
    date_tab,
    text="",
    font=("Segoe UI", 35, "bold"),
    bg=BG,
    fg=PURPLE
)
clock_label.pack(pady=5)

date_label = tk.Label(
    date_tab,
    text="",
    font=("Segoe UI", 15),
    bg=BG,
    fg=WHITE
)
date_label.pack()

day_label = tk.Label(
    date_tab,
    text="",
    font=("Segoe UI", 12),
    bg=BG,
    fg=GREY
)
day_label.pack(pady=5)


def update_clock():

    now = datetime.now()

    clock_label.config(
        text=now.strftime("%I:%M:%S %p")
    )

    date_label.config(
        text=now.strftime("%d %B %Y")
    )

    day_label.config(
        text=now.strftime("%A")
    )

    clock_label.after(1000, update_clock)


update_clock()


# Date difference

tk.Label(
    date_tab,
    text="DATE DIFFERENCE CALCULATOR",
    font=("Segoe UI", 13, "bold"),
    bg=BG,
    fg=BLUE
).pack(pady=8)

date_inputs = tk.Frame(date_tab, bg=BG)
date_inputs.pack()

start_date = tk.Entry(
     date_inputs,
    font=("Segoe UI", 11),
    bg=DISPLAY,
    fg=WHITE,
    insertbackground=WHITE,
    width=15,
    justify="center"
)
start_date.pack(side="left", padx=8, ipady=7)

end_date = tk.Entry(
    date_inputs,
    font=("Segoe UI", 11),
    bg=DISPLAY,
    fg=WHITE,
    insertbackground=WHITE,
    width=15,
    justify="center"
)
end_date.pack(side="left", padx=8, ipady=7)

start_date.insert(0, date.today().strftime("%d/%m/%Y"))
end_date.insert(0, date.today().strftime("%d/%m/%Y"))


date_result = tk.Label(
    date_tab,
    text="Enter dates in DD/MM/YYYY format.",
    font=("Segoe UI", 11),
    bg=PANEL,
    fg=WHITE,
    padx=15,
    pady=10
)
date_result.pack(pady=8)


def calculate_date_difference():

    try:

        d1 = datetime.strptime(
            start_date.get(),
            "%d/%m/%Y"
        ).date()

        d2 = datetime.strptime(
            end_date.get(),
            "%d/%m/%Y"
        ).date()

        difference = abs((d2 - d1).days)

        date_result.config(
            text=f"Difference: {difference} days"
        )

    except ValueError:

        messagebox.showerror(
            "Date Error",
            "Use DD/MM/YYYY format."
        )


tk.Button(
    date_tab,
    text="CALCULATE DATE DIFFERENCE",
    bg=PURPLE,
    fg=WHITE,
    font=("Segoe UI", 10, "bold"),
    bd=0,
    padx=15,
    pady=8,
    command=calculate_date_difference
).pack(pady=3)


# Add or subtract days

tk.Label(
    date_tab,
    text="ADD / SUBTRACT DAYS",
    font=("Segoe UI", 13, "bold"),
    bg=BG,
    fg=BLUE
).pack(pady=8)

add_frame = tk.Frame(date_tab, bg=BG)
add_frame.pack()

base_date = tk.Entry(
    add_frame,
    font=("Segoe UI", 11),
    bg=DISPLAY,
    fg=WHITE,
    insertbackground=WHITE,
    width=15,
    justify="center"
)
base_date.pack(side="left", padx=5, ipady=7)

base_date.insert(0, date.today().strftime("%d/%m/%Y"))

days_input = tk.Entry(
    add_frame,
    font=("Segoe UI", 11),
    bg=DISPLAY,
    fg=WHITE,
    insertbackground=WHITE,
    width=10,
    justify="center"
)
days_input.pack(side="left", padx=5, ipady=7)

add_result = tk.Label(
    date_tab,
    text="Result will appear here.",
    font=("Segoe UI", 11),
    bg=PANEL,
    fg=WHITE,
    padx=15,
    pady=8
)
add_result.pack(pady=7)


def calculate_new_date():

    try:

        original = datetime.strptime(
            base_date.get(),
            "%d/%m/%Y"
        ).date()

        days = int(days_input.get())

        new_date = original + timedelta(days=days)

        add_result.config(
            text=f"New date: {new_date.strftime('%d/%m/%Y')}"
        )

    except ValueError:

        messagebox.showerror(
            "Error",
            "Enter a valid date and whole number of days."
        )


tk.Button(
    date_tab,
    text="CALCULATE NEW DATE",
    bg=BLUE,
    fg=WHITE,
    font=("Segoe UI", 10, "bold"),
    bd=0,
    padx=15,
    pady=8,
    command=calculate_new_date
).pack(pady=3)


 
# 5. AGE CALCULATOR


age_tab = tk.Frame(notebook, bg=BG)
notebook.add(age_tab, text="  Age Calculator  ")

tk.Label(
    age_tab,
    text="AGE CALCULATOR",
    font=("Segoe UI", 23, "bold"),
    bg=BG,
    fg=WHITE
).pack(pady=35)

tk.Label(
    age_tab,
    text="Enter your date of birth",
    font=("Segoe UI", 13),
    bg=BG,
    fg=GREY
).pack(pady=10)

dob_entry = tk.Entry(
    age_tab,
    font=("Segoe UI", 18),
    bg=DISPLAY,
    fg=WHITE,
    insertbackground=WHITE,
    bd=0,
    justify="center",
    width=20
)

dob_entry.pack(pady=15, ipady=12)

dob_entry.insert(0, "DD/MM/YYYY")


age_result = tk.Label(
    age_tab,
    text="Your age will appear here.",
    font=("Segoe UI", 16),
    bg=PANEL,
    fg=WHITE,
    padx=25,
    pady=30
)

age_result.pack(pady=30)


def calculate_age():

    try:

        birth = datetime.strptime(
            dob_entry.get(),
            "%d/%m/%Y"
        ).date()

        today = date.today()

        if birth > today:
            raise ValueError("Birth date cannot be in the future.")

        years = today.year - birth.year
        months = today.month - birth.month
        days = today.day - birth.day

        if days < 0:

            previous_month = today.month - 1

            previous_year = today.year

            if previous_month == 0:
                previous_month = 12
                previous_year -= 1

            days_in_previous_month = calendar.monthrange(
                previous_year,
                previous_month
            )[1]

            days += days_in_previous_month
            months -= 1

        if months < 0:
            months += 12
            years -= 1

        total_days = (today - birth).days

        age_result.config(
            text=(
                f"YOUR AGE\n\n"
                f"{years} Years  |  {months} Months  |  {days} Days\n\n"
                f"Total Days Lived: {total_days:,}"
            )
        )

    except ValueError:

        messagebox.showerror(
            "Invalid Date",
            "Enter a valid date in DD/MM/YYYY format."
        )


tk.Button(
    age_tab,
    text="CALCULATE MY AGE",
    font=("Segoe UI", 13, "bold"),
    bg=PURPLE,
    fg=WHITE,
    bd=0,
    padx=30,
    pady=15,
    cursor="hand2",
    command=calculate_age
).pack()


# FOOTER


tk.Label(
    root,
    text="ULTIMATE CALCULATOR 2.0  |  BUILT WITH PYTHON & TKINTER",
    font=("Segoe UI", 9),
    bg=BG,
    fg=GREY
).pack(pady=8)


# START APPLICATION


root.mainloop()