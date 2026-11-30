import tkinter as tk
import random


CASES = [
    # Sine
    {
        "given": ("O", "H"),
        "find": "θ",
        "lines": [
            "sin(θ) = O / H",
            "θ = sin⁻¹(O / H)",
        ],
    },
    {
        "given": ("H", "θ"),
        "find": "O",
        "lines": [
            "sin(θ) = O / H",
            "H sin(θ) = O",
            "O = H sin(θ)",
        ],
    },
    {
        "given": ("O", "θ"),
        "find": "H",
        "lines": [
            "sin(θ) = O / H",
            "H sin(θ) = O",
            "H = O / sin(θ)",
        ],
    },

    # Cosine
    {
        "given": ("A", "H"),
        "find": "θ",
        "lines": [
            "cos(θ) = A / H",
            "θ = cos⁻¹(A / H)",
        ],
    },
    {
        "given": ("H", "θ"),
        "find": "A",
        "lines": [
            "cos(θ) = A / H",
            "H cos(θ) = A",
            "A = H cos(θ)",
        ],
    },
    {
        "given": ("A", "θ"),
        "find": "H",
        "lines": [
            "cos(θ) = A / H",
            "H cos(θ) = A",
            "H = A / cos(θ)",
        ],
    },

    # Tangent
    {
        "given": ("O", "A"),
        "find": "θ",
        "lines": [
            "tan(θ) = O / A",
            "θ = tan⁻¹(O / A)",
        ],
    },
    {
        "given": ("A", "θ"),
        "find": "O",
        "lines": [
            "tan(θ) = O / A",
            "A tan(θ) = O",
            "O = A tan(θ)",
        ],
    },
    {
        "given": ("O", "θ"),
        "find": "A",
        "lines": [
            "tan(θ) = O / A",
            "A tan(θ) = O",
            "A = O / tan(θ)",
        ],
    },

    # Pythagoras
    {
        "given": ("O", "A"),
        "find": "H",
        "lines": [
            "H² = O² + A²",
            "H = √(O² + A²)",
        ],
    },
    {
        "given": ("H", "O"),
        "find": "A",
        "lines": [
            "H² = O² + A²",
            "A² = H² - O²",
            "A = √(H² - O²)",
        ],
    },
    {
        "given": ("H", "A"),
        "find": "O",
        "lines": [
            "H² = O² + A²",
            "O² = H² - A²",
            "O = √(H² - A²)",
        ],
    },
]


class TrigProgram:
    def __init__(self, root):
        self.root = root
        self.root.title("Trigonometry")
        self.root.configure(bg="white")
        self.root.attributes("-fullscreen", True)

        self.root.bind("<Escape>", lambda event: self.root.destroy())

        self.canvas = tk.Canvas(
            root,
            bg="white",
            highlightthickness=0
        )
        self.canvas.pack(fill="both", expand=True)

        self.question_text = self.canvas.create_text(
            0,
            0,
            text="",
            font=("Arial", 26),
            fill="black",
            anchor="n"
        )

        self.formula_items = []

        self.button_frame = tk.Frame(root, bg="white")
        self.button_frame.pack(side="bottom", pady=20)

        tk.Button(
            self.button_frame,
            text="New question",
            font=("Arial", 16),
            command=self.new_question
        ).pack(side="left", padx=10)

        self.canvas.bind("<Configure>", self.resize_canvas)
        self.canvas.bind("<Button-1>", self.show_next)

        self.new_question()

    def resize_canvas(self, event=None):
        width = self.canvas.winfo_width()

        self.canvas.coords(
            self.question_text,
            width / 2,
            40
        )

        self.position_formulae()

    def position_formulae(self):
        width = self.canvas.winfo_width()
        height = self.canvas.winfo_height()

        start_y = height / 2
        line_spacing = 65

        for i, item in enumerate(self.formula_items):
            self.canvas.coords(
                item,
                width / 2,
                start_y + i * line_spacing
            )

    def new_question(self):
        self.case = random.choice(CASES)
        self.lines = self.case["lines"]
        self.index = 0

        given = ", ".join(self.case["given"])
        find = self.case["find"]

        self.canvas.itemconfigure(
            self.question_text,
            text=f"Given {given}, find {find}"
        )

        for item in self.formula_items:
            self.canvas.delete(item)

        self.formula_items = []

        # Display the initial formula in red.
        self.add_formula(self.lines[0], "red")
        self.index = 1

        self.position_formulae()

    def add_formula(self, formula, colour):
        item = self.canvas.create_text(
            0,
            0,
            text=formula,
            font=("Arial", 34),
            fill=colour,
            anchor="center"
        )

        self.formula_items.append(item)

    def show_next(self, event=None):
        if self.index >= len(self.lines):
            return

        self.add_formula(
            self.lines[self.index],
            "black"
        )

        self.index += 1
        self.position_formulae()

    def show_all(self):
        while self.index < len(self.lines):
            self.add_formula(
                self.lines[self.index],
                "black"
            )
            self.index += 1

        self.position_formulae()


root = tk.Tk()
app = TrigProgram(root)
root.mainloop()
