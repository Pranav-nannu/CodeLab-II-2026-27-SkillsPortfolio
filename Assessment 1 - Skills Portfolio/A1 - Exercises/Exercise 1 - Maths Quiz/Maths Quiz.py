from tkinter import *
from tkinter import ttk
import random

root = Tk()
root.title("Maths Quiz")
root.geometry("760x600")
root.minsize(650, 550)
root.configure(bg="#0F172A")

level_difficulty = ""
score = 0
question_number = 0
attempts = 0
num1 = 0
num2 = 0
operation = ""

BACKGROUND = "#0F172A"
CARD = "#1E293B"
BLUE = "#3B82F6"
WHITE = "#F8FAFC"
GREY = "#94A3B8"
GREEN = "#22C55E"
RED = "#EF4444"

def clear_screen():
    for widget in root.winfo_children():
        widget.destroy()

def create_button(parent, text, command, colour=BLUE):
    return Button(
        parent,
        text=text,
        command=command,
        font=("Arial", 12, "bold"),
        bg=colour,
        fg=WHITE,
        activebackground=colour,
        activeforeground=WHITE,
        relief=FLAT,
        cursor="hand2",
        padx=20,
        pady=12
    )

def display_menu():
    global score, question_number, attempts

    score = 0
    question_number = 0
    attempts = 0

    clear_screen()

    main_frame = Frame(root, bg=BACKGROUND)
    main_frame.pack(expand=True, fill=BOTH, padx=30, pady=25)

    Label(
        main_frame,
        text="MATHS QUIZ",
        font=("Arial", 32, "bold"),
        bg=BACKGROUND,
        fg=WHITE
    ).pack(pady=(30, 5))

    Label(
        main_frame,
        text="Challenge your mathematical skills",
        font=("Arial", 13),
        bg=BACKGROUND,
        fg=GREY
    ).pack(pady=(0, 30))

    card = Frame(main_frame, bg=CARD, padx=30, pady=25)
    card.pack(fill=X, padx=35)

    Label(
        card,
        text="SELECT DIFFICULTY",
        font=("Arial", 17, "bold"),
        bg=CARD,
        fg=WHITE
    ).pack(pady=(5, 20))

    difficulties = [
        ("EASY", "easy", "#16A34A"),
        ("MODERATE", "moderate", "#D97706"),
        ("ADVANCED", "advanced", "#DC2626")
    ]

    for title, level, colour in difficulties:
        level_frame = Frame(card, bg=CARD)
        level_frame.pack(fill=X, pady=7)

        button = create_button(
            level_frame,
            title,
            lambda selected=level: start_quiz(selected),
            colour
        )
        button.pack(fill=X)

    Label(
        main_frame,
        text="10 Questions  |  2 Attempts  |  Maximum Score: 100",
        font=("Arial", 10),
        bg=BACKGROUND,
        fg=GREY
    ).pack(pady=25)

def randomInt(level):
    if level == "easy":
        return random.randint(1, 9)

    elif level == "moderate":
        return random.randint(10, 99)

    elif level == "advanced":
        return random.randint(1000, 9999)

def decideOperation():
    return random.choice(["+", "-"])

def start_quiz(difficulty):
    global level_difficulty, score, question_number, attempts
    global question_label, answer_entry, result_label
    global score_label, progress_bar, progress_label, submit_button

    level_difficulty = difficulty
    score = 0
    question_number = 0
    attempts = 0

    clear_screen()

    main_frame = Frame(root, bg=BACKGROUND)
    main_frame.pack(fill=BOTH, expand=True, padx=35, pady=25)

    top_frame = Frame(main_frame, bg=BACKGROUND)
    top_frame.pack(fill=X)

    Label(
        top_frame,
        text=f"{difficulty.upper()} QUIZ",
        font=("Arial", 21, "bold"),
        bg=BACKGROUND,
        fg=WHITE
    ).pack(side=LEFT)

    score_label = Label(
        top_frame,
        text="SCORE: 0",
        font=("Arial", 13, "bold"),
        bg=BACKGROUND,
        fg=GREEN
    )
    score_label.pack(side=RIGHT)

    progress_frame = Frame(main_frame, bg=BACKGROUND)
    progress_frame.pack(fill=X, pady=(25, 10))

    progress_label = Label(
        progress_frame,
        text="QUESTION 1 OF 10",
        font=("Arial", 10, "bold"),
        bg=BACKGROUND,
        fg=GREY
    )
    progress_label.pack(anchor="w", pady=(0, 8))

    style = ttk.Style()
    style.theme_use("clam")
    style.configure(
        "Quiz.Horizontal.TProgressbar",
        troughcolor=CARD,
        background=BLUE,
        thickness=12
    )

    progress_bar = ttk.Progressbar(
        progress_frame,
        style="Quiz.Horizontal.TProgressbar",
        maximum=10,
        value=0
    )
    progress_bar.pack(fill=X)

    question_card = Frame(
        main_frame,
        bg=CARD,
        padx=25,
        pady=35
    )
    question_card.pack(fill=BOTH, expand=True, pady=20)

    Label(
        question_card,
        text="SOLVE THE QUESTION",
        font=("Arial", 12, "bold"),
        bg=CARD,
        fg=GREY
    ).pack(pady=(5, 15))

    question_label = Label(
        question_card,
        text="",
        font=("Arial", 30, "bold"),
        bg=CARD,
        fg=WHITE
    )
    question_label.pack(pady=15)

    answer_entry = Entry(
        question_card,
        font=("Arial", 19),
        justify=CENTER,
        width=15,
        bg="#F8FAFC",
        fg="#0F172A",
        relief=FLAT
    )
    answer_entry.pack(pady=15, ipady=8)

    submit_button = create_button(
        question_card,
        "SUBMIT ANSWER",
        isCorrect
    )
    submit_button.pack(pady=10)

    result_label = Label(
        question_card,
        text="Enter your answer above",
        font=("Arial", 12),
        bg=CARD,
        fg=GREY
    )
    result_label.pack(pady=10)
    answer_entry.bind("<Return>", lambda event: isCorrect())
    displayProblem()

def displayProblem():
    global num1, num2, operation, attempts
    if question_number >= 10:
        displayResults()
        return

    attempts = 0

    num1 = randomInt(level_difficulty)
    num2 = randomInt(level_difficulty)
    operation = decideOperation()

    question_label.config(
        text=f"{num1}  {operation}  {num2}  =  ?"
    )

    progress_label.config(
        text=f"QUESTION {question_number + 1} OF 10"
    )

    progress_bar.config(value=question_number)

    answer_entry.config(state=NORMAL)
    answer_entry.delete(0, END)
    submit_button.config(state=NORMAL)
    result_label.config(
        text="Enter your answer above",
        fg=GREY
    )
    answer_entry.focus()

def isCorrect():
    global score, question_number, attempts

    try:
        user_answer = int(answer_entry.get())
    except ValueError:
        result_label.config(
            text="Please enter a valid number!",
            fg=RED
        )
        return
    if operation == "+":
        correct_answer = num1 + num2
    else:
        correct_answer = num1 - num2
    if user_answer == correct_answer:
        if attempts == 0:
            score += 10
            result_label.config(
                text="CORRECT! +10 POINTS",
                fg=GREEN
            )
        else:
            score += 5
            result_label.config(
                text="CORRECT! +5 POINTS",
                fg=GREEN
            )

        score_label.config(text=f"SCORE: {score}")

        question_number += 1
        submit_button.config(state=DISABLED)

        root.after(1000, displayProblem)

    else:
        if attempts == 0:
            attempts += 1

            result_label.config(
                text="INCORRECT! TRY AGAIN",
                fg=RED
            )

            answer_entry.delete(0, END)
            answer_entry.focus()

        else:
            result_label.config(
                text=f"INCORRECT! ANSWER: {correct_answer}",
                fg=RED
            )

            question_number += 1
            submit_button.config(state=DISABLED)

            root.after(1500, displayProblem)

def displayResults():
    clear_screen()

    main_frame = Frame(root, bg=BACKGROUND)
    main_frame.pack(expand=True, fill=BOTH, padx=35, pady=35)
    if score > 90:
        grade = "A+"
        message = "Outstanding performance!"

    elif score >= 80:
        grade = "A"
        message = "Excellent work!"

    elif score >= 70:
        grade = "B"
        message = "Well done!"

    elif score >= 60:
        grade = "C"
        message = "Good effort!"

    elif score >= 50:
        grade = "D"
        message = "Keep practising!"

    else:
        grade = "F"
        message = "Keep trying. You can improve!"

    card = Frame(main_frame, bg=CARD, padx=35, pady=35)
    card.pack(expand=True, fill=BOTH)

    Label(
        card,
        text="QUIZ COMPLETED!",
        font=("Arial", 27, "bold"),
        bg=CARD,
        fg=WHITE
    ).pack(pady=(15, 10))

    Label(
        card,
        text=message,
        font=("Arial", 13),
        bg=CARD,
        fg=GREY
    ).pack(pady=10)

    Label(
        card,
        text=f"{score} / 100",
        font=("Arial", 38, "bold"),
        bg=CARD,
        fg=GREEN
    ).pack(pady=15)

    Label(
        card,
        text=f"YOUR GRADE: {grade}",
        font=("Arial", 20, "bold"),
        bg=CARD,
        fg=BLUE
    ).pack(pady=10)

    create_button(
        card,
        "PLAY AGAIN",
        display_menu,
        BLUE
    ).pack(pady=(25, 10))

    create_button(
        card,
        "EXIT",
        root.destroy,
        "#475569"
    ).pack(pady=5)

if __name__ == "__main__":
    display_menu()

root.mainloop()