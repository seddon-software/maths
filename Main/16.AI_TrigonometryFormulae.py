
import tkinter as tk
import random


RATIOS = [
    {
        "formula": "sin(θ) = O / H",
        "variables": ["O", "H", "θ"],
        "answers": {
            "O": [
                "sin(θ) = O / H",
                "H sin(θ) = O",
                "O = H sin(θ)"
            ],
            "H": [
                "sin(θ) = O / H",
                "H sin(θ) = O",
                "H = O / sin(θ)"
            ],
            "θ": [
                "sin(θ) = O / H",
                "θ = sin⁻¹(O / H)"
            ]
        }
    },
    {
        "formula": "cos(θ) = A / H",
        "variables": ["A", "H", "θ"],
        "answers": {
            "A": [
                "cos(θ) = A / H",
                "H cos(θ) = A",
                "A = H cos(θ)"
            ],
            "H": [
                "cos(θ) = A / H",
                "H cos(θ) = A",
                "H = A / cos(θ)"
            ],
            "θ": [
                "cos(θ) = A / H",
                "θ = cos⁻¹(A / H)"
            ]
        }
    },
    {
        "formula": "tan(θ) = O / A",
        "variables": ["O", "A", "θ"],
        "answers": {
            "O": [
                "tan(θ) = O / A",
                "A tan(θ) = O",
                "O = A tan(θ)"
            ],
            "A": [
                "tan(θ) = O / A",
                "A tan(θ) = O",
                "A = O / tan(θ)"
            ],
            "θ": [
                "tan(θ) = O / A",
                "θ = tan⁻¹(O / A)"
            ]
        }
    },
    {
        "formula": "H² = O² + A²",
        "variables": ["H", "O", "A"],
        "answers": {
            "H": [
                "H² = O² + A²",
                "H² = O² + A²",
                "H = √(O² + A²)"
            ],
            "O": [
                "H² = O² + A²",
                "O² = H² - A²",
                "O = √(H² - A²)"
            ],
            "A": [
                "H² = O² + A²",
                "A² = H² - O²",
                "A = √(H² - O²)"
            ]
        }
    }
]


class TrigQuiz:

    def __init__(self, root):
        self.root = root
        self.root.title("Algebraic Trigonometry")
        self.root.geometry("700x520")
        self.root.configure(bg="white")

        self.question = None
        self.lines = []
        self.step_index = 0

        tk.Label(
            root,
            text="Algebraic Trigonometry",
            font=("Arial", 22, "bold"),
            bg="white"
        ).pack(pady=15)

        self.question_label = tk.Label(
            root,
            text="Click New question to begin",
            font=("Arial", 18),
            bg="white"
        )
        self.question_label.pack(pady=20)

        self.formula_label = tk.Label(
            root,
            text="",
            font=("Arial", 22),
            bg="white"
        )
        self.formula_label.pack(pady=10)

        self.steps = tk.Text(
            root,
            height=9,
            width=55,
            font=("Arial", 16),
            wrap="word",
            bg="white",
            relief="flat",
            borderwidth=0,
            highlightthickness=0
        )
        self.steps.pack(
            padx=20,
            pady=15,
            fill="both",
            expand=True
        )

        self.steps.config(state="disabled")

        buttons = tk.Frame(root, bg="white")
        buttons.pack(pady=15)

        tk.Button(
            buttons,
            text="New question",
            font=("Arial", 14),
            command=self.new_question
        ).pack(side="left", padx=10)

        tk.Button(
            buttons,
            text="Show all",
            font=("Arial", 14),
            command=self.show_all
        ).pack(side="left", padx=10)

        self.root.bind_all("<Button-1>", self.on_click)

    def set_steps(self, text):
        self.steps.config(state="normal")
        self.steps.delete("1.0", "end")
        self.steps.insert("1.0", text)
        self.steps.config(state="disabled")

    def new_question(self):
        ratio = random.choice(RATIOS)

        target = random.choice(ratio["variables"])

        given = [
            variable
            for variable in ratio["variables"]
            if variable != target
        ]

        self.question = {
            "ratio": ratio,
            "target": target,
            "given": given
        }

        self.question_label.config(
            text=f"Given {given[0]} and {given[1]}, "
                 f"find {target}"
        )

        self.formula_label.config(
            text=ratio["formula"]
        )

        self.lines = ratio["answers"][target][:]

        self.step_index = 0
        self.set_steps("")

    def show_next_line(self):
        if self.step_index >= len(self.lines):
            return

        self.steps.config(state="normal")

        self.steps.insert(
            "end",
            self.lines[self.step_index] + "\n\n"
        )

        self.steps.config(state="disabled")

        self.step_index += 1

    def show_all(self):
        if self.question is None:
            return

        self.set_steps("\n\n".join(self.lines))
        self.step_index = len(self.lines)

    def on_click(self, event):
        if isinstance(event.widget, tk.Button):
            return

        self.show_next_line()


root = tk.Tk()
app = TrigQuiz(root)
root.mainloop()
