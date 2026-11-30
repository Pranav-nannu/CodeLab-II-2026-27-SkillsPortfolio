from tkinter import *
import random

root = Tk()
root.title("Maths Quiz")
root.geometry("400x350")

level_difficulty = ""
score = 0
question_number = 0
attempts = 0
num1 = 0
num2 = 0
operation = ""

def display_menu():
    global score, question_number, attempts

    score = 0
    question_number = 0
    attempts = 0

    for widget in root.winfo_children():
        widget.destroy()

    label = Label(root, text="Select Difficulty Level",
                  font=("Helvetica", 16))
    label.pack(pady=20)

    easy_button = Button(root, text="Easy",
                         command=lambda: start_quiz("easy"))
    easy_button.pack(pady=10)

    medium_button = Button(root, text="Medium",
                           command=lambda: start_quiz("medium"))
    medium_button.pack(pady=10)

    hard_button = Button(root, text="Hard",
                         command=lambda: start_quiz("hard"))
    hard_button.pack(pady=10)

def randomInt(level):
    if level == "easy":
        return random.randint(1, 9)
    elif level == "medium":
        return random.randint(10, 99)
    elif level == "hard":
      return random.randint(1000, 9999)

def decideOperation():
    return random.choice(["+", "-"])

def start_quiz(difficulty):
    global level_difficulty, score, question_number, attempts

    level_difficulty = difficulty
    score = 0
    question_number = 0
    attempts = 0

    for widget in root.winfo_children():
        widget.destroy()

    global question_label, answer_entry, result_label
    global score_label, submit_button

    label = Label(root, text=f"{difficulty.title()} Quiz",
                  font=("Helvetica", 18))
    label.pack(pady=10)

    question_label = Label(root, text="", font=("Helvetica", 16))
    question_label.pack(pady=15)

    answer_entry = Entry(root, font=("Helvetica", 16))
    answer_entry.pack(pady=10)

    submit_button = Button(root, text="Submit Answer",
                           command=isCorrect)
    submit_button.pack(pady=10)

    result_label = Label(root, text="", font=("Helvetica", 12))
    result_label.pack(pady=10)

    score_label = Label(root, text="Score: 0",
                        font=("Helvetica", 12))
    score_label.pack(pady=5)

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
        text=f"Question {question_number + 1}: "
             f"{num1} {operation} {num2} = ?"
    )

    answer_entry.delete(0, END)
    result_label.config(text="")
    answer_entry.focus()

def isCorrect():
    global score, question_number, attempts

    try:
        user_answer = int(answer_entry.get())
    except ValueError:
        result_label.config(text="Please enter a valid number!",
                            fg="red")
        return

    if operation == "+":
        correct_answer = num1 + num2
    else:
        correct_answer = num1 - num2

    if user_answer == correct_answer:

        if attempts == 0:
            score += 10
            result_label.config(text="Correct! +10 points",
                                fg="green")
        else:
            score += 5
            result_label.config(text="Correct! +5 points",
                                fg="green")

        score_label.config(text=f"Score: {score}")

        question_number += 1
        root.after(1000, displayProblem)

    else:
        if attempts == 0:
            attempts += 1
            result_label.config(text="Incorrect! Try again.",
                                fg="red")
            answer_entry.delete(0, END)
            answer_entry.focus()

        else:
            result_label.config(
                text=f"Incorrect! The answer was {correct_answer}.",
                fg="red"
            )

            question_number += 1
            root.after(1500, displayProblem)

def displayResults():
    for widget in root.winfo_children():
        widget.destroy()

    if score > 90:
        grade = "A+"
    elif score >= 80:
        grade = "A"
    elif score >= 70:
        grade = "B"
    elif score >= 60:
        grade = "C"
    elif score >= 50:
        grade = "D"
    else:
        grade = "F"

    result_label = Label(
        root,
        text=f"Quiz Completed!\n\n"
             f"Your score: {score}/100\n"
             f"Your grade: {grade}",
        font=("Helvetica", 18)
    )
    result_label.pack(pady=30)

    replay_button = Button(root, text="Play Again",
                           command=display_menu)
    replay_button.pack(pady=10)

    exit_button = Button(root, text="Exit",
                         command=root.destroy)
    exit_button.pack(pady=10)

def main():
    display_menu()

if __name__ == "__main__":
    main()

root.mainloop()
