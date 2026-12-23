import random
import re
import tkinter as tk
import sympy as sp

# --------------------------------------------------
# SETTINGS
# --------------------------------------------------

WIDTH = 1400
HEIGHT = 650

NUMBER_CHANCE = 0.4   # proportion of questions that use only numbers

# Single-letter variables. "x" is left out because it means multiply.
VARIABLES = ["a", "b", "m", "n", "p", "t", "y", "z"]
SYMBOLS = {name: sp.Symbol(name) for name in VARIABLES}

BG = "white"
BOX_FILL = "#e8f0fa"
BOX_OUTLINE = "#345678"

FONT = ("Arial", 20)

BOX_W = 125
BOX_H = 75
OUTPUT_W = 240
POSITIONS = [150, 500, 850, 1180]

# (entry background, border colour)
COLOURS = {
    "neutral": ("white", BOX_OUTLINE),
    "correct": ("#c8f0c8", "#2e9e44"),
    "wrong": ("#f8c9c9", "#d33333"),
}

# Box indices: 0 = input, 1 = first operation, 2 = second operation, 3 = output
# Only the operation boxes are ever blank.
INSTRUCTIONS = {
    1: "Type the missing operation, e.g. x 5",
    2: "Type the missing operation, e.g. / 3",
}

# --------------------------------------------------
# QUESTION GENERATION
# --------------------------------------------------

def format_expr(expr):
    text = str(sp.expand(expr))
    return text.replace("**", "^").replace("*", "")


def make_question():
    use_numbers = random.random() < NUMBER_CHANCE

    while True:
        if use_numbers:
            start = sp.Integer(random.randint(2, 30))
        else:
            start = SYMBOLS[random.choice(VARIABLES)]

        operations = [
            (random.choice(["+", "-", "x", "/"]), random.randint(2, 9))
            for _ in range(2)
        ]

        result = start
        stages = [start]  # value on each arrow: input, after op 1, after op 2

        for symbol, number in operations:
            if symbol == "+":
                result += number
            elif symbol == "-":
                result -= number
            elif symbol == "x":
                result *= number
            elif symbol == "/":
                result /= number
            stages.append(result)

        # Number questions must only involve positive whole numbers.
        if not use_numbers or all(v.is_integer and v > 0 for v in stages):
            break

    missing = random.randint(1, 2)  # never the first or last box

    return {
        "start": start,
        "operations": operations,
        "stages": stages,
        "result": sp.simplify(result),
        "missing": missing,
        "instruction": INSTRUCTIONS[missing],
    }


# --------------------------------------------------
# WINDOW
# --------------------------------------------------

root = tk.Tk()
root.title("Number Machines")
root.geometry("1450x800")

feedback = tk.Label(root, text="", font=("Arial", 18, "bold"))
feedback.pack(side="bottom", pady=12)

question_label = tk.Label(root, font=("Arial", 18))
question_label.pack(side="bottom", pady=5)

canvas = tk.Canvas(
    root,
    width=WIDTH,
    height=HEIGHT,
    bg=BG,
    highlightthickness=0
)
canvas.pack(side="top", fill="both", expand=True, padx=15, pady=10)

answer_var = tk.StringVar()

# The answer box lives on the canvas, inside whichever box is missing.
answer_entry = tk.Entry(
    canvas,
    textvariable=answer_var,
    font=FONT,
    width=6,
    justify="center",
    relief="flat",
    bg="white",
    highlightthickness=3,
    highlightbackground=BOX_OUTLINE,
    highlightcolor=BOX_OUTLINE
)


# --------------------------------------------------
# DRAWING
# --------------------------------------------------

question = None
revealed = set()  # arrows whose value is currently showing


def box_width(index):
    return OUTPUT_W if index == 3 else BOX_W


def draw_box(index, text):
    cx = POSITIONS[index]
    cy = 300
    w = box_width(index)

    canvas.create_rectangle(
        cx - w / 2,
        cy - BOX_H / 2,
        cx + w / 2,
        cy + BOX_H / 2,
        fill=BOX_FILL,
        outline=BOX_OUTLINE,
        width=3
    )

    if text is not None:
        canvas.create_text(cx, cy, text=text, font=FONT)


def draw_arrow(index, x1, y1, x2, y2):
    tag = "arrow{}".format(index)

    # Wide line underneath, same colour as the background, makes the arrow
    # easier to click.
    canvas.create_line(x1, y1, x2, y2, width=28, fill=BG, tags=(tag,))
    canvas.create_line(x1, y1, x2, y2, arrow=tk.LAST, width=3, tags=(tag,))

    canvas.tag_bind(tag, "<Button-1>", lambda event, i=index: toggle_arrow(i))
    canvas.tag_bind(tag, "<Enter>", lambda event: canvas.config(cursor="hand2"))
    canvas.tag_bind(tag, "<Leave>", lambda event: canvas.config(cursor=""))


def draw_arrow_labels():
    canvas.delete("arrow_label")

    for i in revealed:
        x = (
            POSITIONS[i] + box_width(i) / 2
            + POSITIONS[i + 1] - box_width(i + 1) / 2
        ) / 2
        canvas.create_text(
            x, 255,
            text=format_expr(question["stages"][i]),
            font=("Arial", 20, "bold"),
            fill="#b35a00",
            tags=("arrow_label",)
        )


def toggle_arrow(index):
    if index in revealed:
        revealed.remove(index)
    else:
        revealed.add(index)
    draw_arrow_labels()


def draw_question():
    canvas.delete("all")

    cy = 300
    missing = question["missing"]

    texts = [
        str(question["start"]),
        "{} {}".format(*question["operations"][0]),
        "{} {}".format(*question["operations"][1]),
        format_expr(question["result"]),
    ]

    for i in range(4):
        draw_box(i, None if i == missing else texts[i])

    # Put the entry field inside the missing box.
    canvas.create_window(POSITIONS[missing], cy, window=answer_entry)

    for i in range(3):
        draw_arrow(
            i,
            POSITIONS[i] + box_width(i) / 2,
            cy,
            POSITIONS[i + 1] - box_width(i + 1) / 2,
            cy
        )

    draw_arrow_labels()

    canvas.create_text(
        WIDTH / 2,
        100,
        text="NUMBER MACHINE",
        font=("Arial", 28, "bold")
    )


def set_state(state):
    bg, border = COLOURS[state]
    answer_entry.config(
        bg=bg,
        highlightbackground=border,
        highlightcolor=border
    )


# --------------------------------------------------
# EVALUATING ANSWERS
# --------------------------------------------------

def evaluate(entered):
    """
    Returns one of:
      "empty"       nothing typed
      "incomplete"  could still become correct
      "correct"
      "wrong"
    """
    entered = entered.strip()

    if not entered:
        return "empty"

    cleaned = re.sub(r"\s+", "", entered.lower())
    cleaned = cleaned.replace("×", "x").replace("*", "x").replace("÷", "/")

    match = re.fullmatch(r"([x+\-/])(\d*)", cleaned)

    if not match:
        return "wrong"

    symbol, digits = match.groups()
    missing = question["missing"]
    before = question["stages"][missing - 1]
    after = question["stages"][missing]

    # The number needed to make this symbol work.
    if symbol == "+":
        needed = after - before
    elif symbol == "-":
        needed = before - after
    elif symbol == "x":
        needed = after / before
    else:
        needed = before / after
    needed = sp.simplify(needed)

    if not (needed.is_integer and needed > 0):
        return "wrong"

    if not digits:
        return "incomplete"

    target = str(needed)

    if digits == target:
        return "correct"
    if target.startswith(digits):
        return "incomplete"
    return "wrong"


def show_correct():
    set_state("correct")
    feedback.config(text="Correct!", fg="green")


def show_wrong():
    set_state("wrong")
    feedback.config(text="Not quite. Try again.", fg="red")


def on_change(*_):
    """Runs on every keystroke."""
    if question is None:
        return

    result = evaluate(answer_var.get())

    if result == "correct":
        show_correct()
    elif result == "wrong":
        show_wrong()
    else:
        set_state("neutral")
        feedback.config(text="")


def check_answer():
    """Enter key: gives a final verdict straight away."""
    result = evaluate(answer_var.get())

    if result == "correct":
        show_correct()
    elif result == "empty":
        set_state("neutral")
        feedback.config(text="Please enter an answer.", fg="red")
    elif result == "incomplete":
        set_state("wrong")
        feedback.config(text="Enter an operation and a number, e.g. x 5", fg="red")
    else:
        show_wrong()


# --------------------------------------------------
# NEXT QUESTION
# --------------------------------------------------

def new_question():
    global question

    question = make_question()
    revealed.clear()

    answer_var.set("")
    set_state("neutral")
    draw_question()

    question_label.config(text=question["instruction"])
    feedback.config(text="")

    answer_entry.focus_set()


def background_click(event):
    """Any click on white space (not on a box, arrow or the answer field)."""
    widget = event.widget

    if widget is canvas:
        items = canvas.find_overlapping(
            event.x - 2,
            event.y - 2,
            event.x + 2,
            event.y + 2
        )
        if not items:
            new_question()

    elif widget in (root, question_label, feedback):
        new_question()


# --------------------------------------------------
# KEYBOARD AND MOUSE
# --------------------------------------------------

answer_var.trace_add("write", on_change)
answer_entry.bind("<Return>", lambda event: check_answer())
root.bind("<Button-1>", background_click)
root.bind_all("<Escape>", lambda event: root.destroy())

new_question()
root.mainloop()
