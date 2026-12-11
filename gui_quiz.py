
import tkinter as tk
from tkinter import ttk, messagebox
import random
import json
import os

# ---------------- QUESTIONS ----------------

QUESTION_BANK = {
    "Python": [
        {
            "question": "What is the correct file extension for Python?",
            "options": [".pt", ".py", ".python", ".p"],
            "answer": ".py"
        },
        {
            "question": "Which keyword defines a function?",
            "options": ["function", "define", "def", "fun"],
            "answer": "def"
        },
        {
            "question": "Which data type stores True or False?",
            "options": ["String", "Integer", "List", "Boolean"],
            "answer": "Boolean"
        },
        {
            "question": "Which symbol is used for comments?",
            "options": ["//", "#", "<!--", "**"],
            "answer": "#"
        },
        {
            "question": "Which function displays output?",
            "options": ["show()", "display()", "print()", "output()"],
            "answer": "print()"
        },
        {
            "question": "Which collection uses square brackets?",
            "options": ["Tuple", "Dictionary", "List", "Set"],
            "answer": "List"
        },
        {
            "question": "Which operator is used for exponentiation?",
            "options": ["^", "**", "//", "%%"],
            "answer": "**"
        },
        {
            "question": "Which keyword is used for a loop?",
            "options": ["repeat", "loop", "for", "cycle"],
            "answer": "for"
        }
    ],

    "JavaScript": [
        {
            "question": "Which keyword declares a variable?",
            "options": ["var", "define", "variable", "dim"],
            "answer": "var"
        },
        {
            "question": "Which symbol is used for strict equality?",
            "options": ["=", "==", "===", "!="],
            "answer": "==="
        },
        {
            "question": "Which method prints to the console?",
            "options": ["print()", "console.log()", "display()", "output()"],
            "answer": "console.log()"
        },
        {
            "question": "Which keyword creates a constant?",
            "options": ["let", "var", "const", "static"],
            "answer": "const"
        },
        {
            "question": "Which data type represents true or false?",
            "options": ["String", "Boolean", "Number", "Array"],
            "answer": "Boolean"
        },
        {
            "question": "Which method adds an item to an array?",
            "options": ["push()", "remove()", "pop()", "clear()"],
            "answer": "push()"
        },
        {
            "question": "Which symbol starts a single-line comment?",
            "options": ["#", "//", "<!--", "**"],
            "answer": "//"
        },
        {
            "question": "Which keyword defines an asynchronous function?",
            "options": ["wait", "async", "defer", "promise"],
            "answer": "async"
        }
    ],

    "General Knowledge": [
        {
            "question": "What is the capital of Japan?",
            "options": ["Seoul", "Beijing", "Tokyo", "Bangkok"],
            "answer": "Tokyo"
        },
        {
            "question": "Which planet is known as the Red Planet?",
            "options": ["Venus", "Mars", "Jupiter", "Mercury"],
            "answer": "Mars"
        },
        {
            "question": "How many days are in a leap year?",
            "options": ["364", "365", "366", "367"],
            "answer": "366"
        },
        {
            "question": "Which is the largest ocean?",
            "options": ["Atlantic", "Indian", "Arctic", "Pacific"],
            "answer": "Pacific"
        },
        {
            "question": "What is the chemical symbol for water?",
            "options": ["CO2", "O2", "H2O", "NaCl"],
            "answer": "H2O"
        },
        {
            "question": "Which animal is the largest mammal?",
            "options": ["Elephant", "Blue whale", "Giraffe", "Shark"],
            "answer": "Blue whale"
        },
        {
            "question": "How many continents are there?",
            "options": ["Five", "Six", "Seven", "Eight"],
            "answer": "Seven"
        },
        {
            "question": "Which country is famous for the Eiffel Tower?",
            "options": ["Italy", "France", "Germany", "Spain"],
            "answer": "France"
        }
    ]
}

# ---------------- SETTINGS ----------------

TIMER_SECONDS = 15
TOTAL_QUESTIONS = 5
HIGHSCORE_FILE = "highscores.json"

BG = "#101827"
CARD = "#1e293b"
BLUE = "#38bdf8"
WHITE = "#f8fafc"
GREEN = "#4ade80"
RED = "#f87171"
MUTED = "#94a3b8"


# ---------------- HIGH SCORES ----------------

def load_highscores():
    if os.path.exists(HIGHSCORE_FILE):
        try:
            with open(HIGHSCORE_FILE, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return {}
    return {}


def save_highscores(scores):
    with open(HIGHSCORE_FILE, "w") as file:
        json.dump(scores, file, indent=4)


# ---------------- QUIZ APPLICATION ----------------

class QuizApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Python Quiz Pro")
        self.root.geometry("760x650")
        self.root.minsize(650, 600)
        self.root.configure(bg=BG)

        self.highscores = load_highscores()

        self.category = "Python"
        self.questions = []
        self.current = 0
        self.score = 0
        self.selected = tk.StringVar()

        self.time_left = TIMER_SECONDS
        self.timer_job = None
        self.answered = False

        self.setup_styles()
        self.show_home()

    # ---------------- STYLES ----------------

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Custom.Horizontal.TProgressbar",
            troughcolor=CARD,
            background=BLUE,
            bordercolor=CARD,
            lightcolor=BLUE,
            darkcolor=BLUE
        )

        style.configure(
            "Custom.TCombobox",
            fieldbackground=CARD,
            background=CARD,
            foreground=WHITE,
            arrowcolor=WHITE
        )

    # ---------------- SCREEN MANAGEMENT ----------------

    def clear_screen(self):
        self.stop_timer()

        for widget in self.root.winfo_children():
            widget.destroy()

    # ---------------- HOME SCREEN ----------------

    def show_home(self):
        self.clear_screen()

        tk.Label(
            self.root,
            text="PYTHON QUIZ PRO",
            font=("Arial", 28, "bold"),
            bg=BG,
            fg=BLUE
        ).pack(pady=(45, 10))

        tk.Label(
            self.root,
            text="Test your knowledge. Beat your high score!",
            font=("Arial", 12),
            bg=BG,
            fg=MUTED
        ).pack(pady=5)

        card = tk.Frame(self.root, bg=CARD, padx=35, pady=30)
        card.pack(pady=35)

        tk.Label(
            card,
            text="Choose Your Category",
            font=("Arial", 17, "bold"),
            bg=CARD,
            fg=WHITE
        ).pack(pady=12)

        self.category_var = tk.StringVar(value="Python")

        category_box = ttk.Combobox(
            card,
            textvariable=self.category_var,
            values=list(QUESTION_BANK.keys()),
            state="readonly",
            font=("Arial", 12),
            width=25,
            style="Custom.TCombobox"
        )
        category_box.pack(pady=12, ipady=6)

        tk.Label(
            card,
            text=f"{TOTAL_QUESTIONS} Questions  |  {TIMER_SECONDS} Seconds Each",
            font=("Arial", 11),
            bg=CARD,
            fg=MUTED
        ).pack(pady=12)

        tk.Button(
            card,
            text="START QUIZ",
            font=("Arial", 13, "bold"),
            bg="#0284c7",
            fg=WHITE,
            activebackground="#0369a1",
            activeforeground=WHITE,
            relief="flat",
            cursor="hand2",
            padx=35,
            pady=12,
            command=self.start_quiz
        ).pack(pady=18)

        best = self.highscores.get("overall", 0)

        tk.Label(
            self.root,
            text=f"Your Best Overall Score: {best}/{TOTAL_QUESTIONS}",
            font=("Arial", 12, "bold"),
            bg=BG,
            fg=GREEN
        ).pack(pady=5)

        tk.Label(
            self.root,
            text="High scores are saved automatically.",
            font=("Arial", 10),
            bg=BG,
            fg=MUTED
        ).pack()

    # ---------------- START QUIZ ----------------

    def start_quiz(self):
        self.category = self.category_var.get()

        self.questions = random.sample(
            QUESTION_BANK[self.category],
            TOTAL_QUESTIONS
        )

        self.current = 0
        self.score = 0

        self.show_quiz_screen()
        self.show_question()

    # ---------------- QUIZ SCREEN ----------------

    def show_quiz_screen(self):
        self.clear_screen()

        header = tk.Frame(self.root, bg=BG)
        header.pack(fill="x", padx=35, pady=(25, 10))

        tk.Label(
            header,
            text=self.category.upper() + " QUIZ",
            font=("Arial", 20, "bold"),
            bg=BG,
            fg=BLUE
        ).pack(side="left")

        self.timer_label = tk.Label(
            header,
            text="15s",
            font=("Arial", 17, "bold"),
            bg=BG,
            fg=GREEN
        )
        self.timer_label.pack(side="right")

        self.progress_label = tk.Label(
            self.root,
            text="Question 1 of 5",
            font=("Arial", 11),
            bg=BG,
            fg=WHITE
        )
        self.progress_label.pack(pady=8)

        self.progress_bar = ttk.Progressbar(
            self.root,
            style="Custom.Horizontal.TProgressbar",
            orient="horizontal",
            mode="determinate",
            maximum=TOTAL_QUESTIONS,
            length=570
        )
        self.progress_bar.pack(pady=8)

        self.question_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 17, "bold"),
            bg=BG,
            fg=WHITE,
            wraplength=620,
            justify="center"
        )
        self.question_label.pack(pady=(30, 20))

        self.options_frame = tk.Frame(self.root, bg=BG)
        self.options_frame.pack(fill="x", padx=90)

        self.feedback_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 12, "bold"),
            bg=BG,
            fg=WHITE,
            wraplength=600
        )
        self.feedback_label.pack(pady=12)

        # Buttons are placed in a fixed bottom area.
        self.button_frame = tk.Frame(self.root, bg=BG)
        self.button_frame.pack(side="bottom", pady=25)

        self.submit_button = tk.Button(
            self.button_frame,
            text="SUBMIT ANSWER",
            font=("Arial", 12, "bold"),
            bg="#0284c7",
            fg=WHITE,
            activebackground="#0369a1",
            activeforeground=WHITE,
            relief="flat",
            cursor="hand2",
            padx=30,
            pady=12,
            command=self.check_answer
        )
        self.submit_button.pack()

    # ---------------- SHOW QUESTION ----------------

    def show_question(self):
        self.stop_timer()

        self.answered = False
        self.selected.set("")
        self.feedback_label.config(text="")

        for widget in self.options_frame.winfo_children():
            widget.destroy()

        question = self.questions[self.current]

        self.question_label.config(
            text=question["question"]
        )

        self.progress_label.config(
            text=f"Question {self.current + 1} of {TOTAL_QUESTIONS}"
        )

        self.progress_bar["value"] = self.current

        for option in question["options"]:
            option_button = tk.Radiobutton(
                self.options_frame,
                text=option,
                variable=self.selected,
                value=option,
                font=("Arial", 12),
                bg=CARD,
                fg=WHITE,
                selectcolor="#0284c7",
                activebackground=CARD,
                activeforeground=WHITE,
                anchor="w",
                padx=18,
                pady=10,
                cursor="hand2",
                indicatoron=True
            )
            option_button.pack(fill="x", pady=5)

        self.submit_button.config(
            text="SUBMIT ANSWER",
            state="normal",
            command=self.check_answer
        )

        self.time_left = TIMER_SECONDS
        self.update_timer()

    # ---------------- TIMER ----------------

    def update_timer(self):
        self.timer_label.config(
            text=f"{self.time_left}s",
            fg=GREEN if self.time_left > 5 else RED
        )

        if self.time_left <= 0:
            self.time_up()
            return

        self.time_left -= 1

        self.timer_job = self.root.after(
            1000,
            self.update_timer
        )

    def stop_timer(self):
        if self.timer_job is not None:
            self.root.after_cancel(self.timer_job)
            self.timer_job = None

    def time_up(self):
        self.stop_timer()

        if self.answered:
            return

        self.answered = True

        correct = self.questions[self.current]["answer"]

        self.feedback_label.config(
            text=f"Time is up! Correct answer: {correct}",
            fg=RED
        )

        self.submit_button.config(
            text="NEXT QUESTION",
            command=self.next_question
        )

    # ---------------- CHECK ANSWER ----------------

    def check_answer(self):
        if self.answered:
            return

        answer = self.selected.get()

        if not answer:
            messagebox.showwarning(
                "No Answer",
                "Please select an answer first!"
            )
            return

        self.stop_timer()
        self.answered = True

        correct = self.questions[self.current]["answer"]

        if answer == correct:
            self.score += 1

            self.feedback_label.config(
                text="Correct! Excellent work!",
                fg=GREEN
            )
        else:
            self.feedback_label.config(
                text=f"Incorrect! Correct answer: {correct}",
                fg=RED
            )

        self.submit_button.config(
            text="NEXT QUESTION",
            command=self.next_question
        )

    # ---------------- NEXT QUESTION ----------------

    def next_question(self):
        self.current += 1

        if self.current < TOTAL_QUESTIONS:
            self.show_question()
        else:
            self.show_result()

    # ---------------- RESULTS ----------------

    def show_result(self):
        self.stop_timer()

        self.progress_bar["value"] = TOTAL_QUESTIONS

        percentage = (self.score / TOTAL_QUESTIONS) * 100

        previous_best = self.highscores.get(
            self.category, 0
        )

        new_record = self.score > previous_best

        if new_record:
            self.highscores[self.category] = self.score

        overall_best = self.highscores.get("overall", 0)

        if self.score > overall_best:
            self.highscores["overall"] = self.score

        save_highscores(self.highscores)

        self.clear_screen()

        tk.Label(
            self.root,
            text="QUIZ COMPLETED!",
            font=("Arial", 27, "bold"),
            bg=BG,
            fg=BLUE
        ).pack(pady=(65, 20))

        tk.Label(
            self.root,
            text=f"{self.score} / {TOTAL_QUESTIONS}",
            font=("Arial", 48, "bold"),
            bg=BG,
            fg=WHITE
        ).pack(pady=8)

        tk.Label(
            self.root,
            text=f"Your Score: {percentage:.0f}%",
            font=("Arial", 17, "bold"),
            bg=BG,
            fg=GREEN
        ).pack(pady=8)

        if percentage == 100:
            message = "Perfect score! Amazing!"
        elif percentage >= 60:
            message = "Great job! Keep learning!"
        else:
            message = "Good effort! Practice makes perfect!"

        tk.Label(
            self.root,
            text=message,
            font=("Arial", 14),
            bg=BG,
            fg=WHITE
        ).pack(pady=12)

        if new_record:
            record_text = "New category high score!"
        else:
            record_text = f"Category best: {self.highscores.get(self.category, 0)}/{TOTAL_QUESTIONS}"

        tk.Label(
            self.root,
            text=record_text,
            font=("Arial", 12, "bold"),
            bg=BG,
            fg=BLUE
        ).pack(pady=8)

        button_frame = tk.Frame(self.root, bg=BG)
        button_frame.pack(pady=30)

        tk.Button(
            button_frame,
            text="PLAY AGAIN",
            font=("Arial", 11, "bold"),
            bg="#0284c7",
            fg=WHITE,
            activebackground="#0369a1",
            activeforeground=WHITE,
            relief="flat",
            cursor="hand2",
            padx=25,
            pady=12,
            command=self.show_home
        ).pack(side="left", padx=8)

        tk.Button(
            button_frame,
            text="EXIT",
            font=("Arial", 11, "bold"),
            bg="#334155",
            fg=WHITE,
            activebackground="#475569",
            activeforeground=WHITE,
            relief="flat",
            cursor="hand2",
            padx=25,
            pady=12,
            command=self.root.destroy
        ).pack(side="left", padx=8)


# ---------------- RUN APPLICATION ----------------

if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()
