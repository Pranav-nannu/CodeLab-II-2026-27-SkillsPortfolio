
from tkinter import *
from tkinter import messagebox
import os

root = Tk()
root.title("Student Manager")
root.geometry("1100x800")
root.minsize(900, 600)
root.configure(bg="#F4F6FA")

file_path = os.path.join(os.path.dirname(__file__), "studentMarks.txt")

def loadStudents():
    students = []

    try:
        with open(file_path, "r") as file:
            lines = file.readlines()

        for line in lines[1:]:
            data = line.strip().split(",")

            if len(data) == 6:
                student = {
                    "code": data[0],
                    "name": data[1],
                    "cw1": int(data[2]),
                    "cw2": int(data[3]),
                    "cw3": int(data[4]),
                    "exam": int(data[5])
                }
                students.append(student)

    except FileNotFoundError:
        messagebox.showerror("Error", "studentMarks.txt was not found.")

    return students

students = loadStudents()

def courseworkTotal(student):
    return student["cw1"] + student["cw2"] + student["cw3"]

def overallTotal(student):
    return courseworkTotal(student) + student["exam"]

def percentage(student):
    return overallTotal(student) / 160 * 100

def studentGrade(student):
    mark = percentage(student)
    if mark >= 70:
        return "A"
    elif mark >= 60:
        return "B"
    elif mark >= 50:
        return "C"
    elif mark >= 40:
        return "D"
    else:
        return "F"

def displayStudent(student):
    return (
        f"Student Name: {student['name']}\n"
        f"Student Code: {student['code']}\n"
        f"Coursework Total: {courseworkTotal(student)}/60\n"
        f"Exam Mark: {student['exam']}/100\n"
        f"Overall Mark: {overallTotal(student)}/160\n"
        f"Percentage: {percentage(student):.2f}%\n"
        f"Grade: {studentGrade(student)}\n"
        f"{'-' * 45}\n"
    )

def clearMainFrame():
    for widget in main_frame.winfo_children():
        widget.destroy()

def createPageTitle(title, subtitle):
    Label(
        main_frame,
        text=title,
        font=("Arial", 24, "bold"),
        bg="#F4F6FA",
        fg="#172554"
    ).pack(anchor="w", pady=(10, 5))

    Label(
        main_frame,
        text=subtitle,
        font=("Arial", 11),
        bg="#F4F6FA",
        fg="#64748B"
    ).pack(anchor="w", pady=(0, 20))

def createOutput():
    output_frame = Frame(main_frame, bg="white")
    output_frame.pack(fill=BOTH, expand=True)

    scrollbar = Scrollbar(output_frame)
    scrollbar.pack(side=RIGHT, fill=Y)

    output = Text(
        output_frame,
        font=("Consolas", 11),
        bg="white",
        fg="#334155",
        padx=15,
        pady=15,
        wrap=WORD,
        yscrollcommand=scrollbar.set
    )
    output.pack(fill=BOTH, expand=True)

    scrollbar.config(command=output.yview)

    return output

def showDashboard():
    clearMainFrame()

    createPageTitle(
        "Dashboard",
        "Welcome to the Student Management System"
    )

    total_students = len(students)

    if total_students > 0:
        average = sum(percentage(s) for s in students) / total_students
        highest = max(students, key=overallTotal)
        lowest = min(students, key=overallTotal)
    else:
        average = 0
        highest = None
        lowest = None

    cards_frame = Frame(main_frame, bg="#F4F6FA")
    cards_frame.pack(fill=X)

    def createCard(title, value, colour):
        card = Frame(cards_frame, bg="white", padx=20, pady=20)
        card.pack(side=LEFT, fill=BOTH, expand=True, padx=(0, 12))

        Label(
            card,
            text=title,
            font=("Arial", 11),
            bg="white",
            fg="#64748B"
        ).pack(anchor="w")

        Label(
            card,
            text=value,
            font=("Arial", 23, "bold"),
            bg="white",
            fg=colour
        ).pack(anchor="w", pady=(10, 0))

    createCard("Total Students", str(total_students), "#2563EB")
    createCard("Class Average", f"{average:.2f}%", "#059669")

    if highest:
        createCard("Highest Mark", f"{percentage(highest):.2f}%", "#7C3AED")
    else:
        createCard("Highest Mark", "N/A", "#7C3AED")

    Label(
        main_frame,
        text="Class Overview",
        font=("Arial", 17, "bold"),
        bg="#F4F6FA",
        fg="#172554"
    ).pack(anchor="w", pady=(30, 12))

    output = createOutput()

    if students:
        output.insert(END, "STUDENT                         CODE       PERCENTAGE    GRADE\n")
        output.insert(END, "-" * 70 + "\n")

        for student in students:
            output.insert(
                END,
                f"{student['name']:<32}"
                f"{student['code']:<11}"
                f"{percentage(student):>8.2f}%"
                f"{studentGrade(student):>10}\n"
            )
    else:
        output.insert(END, "No student records available.")

def viewAllStudents():
    clearMainFrame()
    createPageTitle("All Students", "View every student record and their results")

    output = createOutput()

    if not students:
        output.insert(END, "No student records available.")
        return

    for student in students:
        output.insert(END, displayStudent(student))

def viewIndividualStudent():
    clearMainFrame()
    createPageTitle("Individual Student", "Search for a student using their student code")

    Label(
        main_frame,
        text="Enter Student Code",
        font=("Arial", 12, "bold"),
        bg="#F4F6FA",
        fg="#334155"
    ).pack(anchor="w")

    code_entry = Entry(main_frame, font=("Arial", 12), width=30)
    code_entry.pack(anchor="w", pady=10)

    output = createOutput()

    def searchStudent():
        code = code_entry.get().strip()
        output.delete("1.0", END)

        for student in students:
            if student["code"] == code:
                output.insert(END, displayStudent(student))
                return

        output.insert(END, "Student not found. Please check the student code.")

    Button(
        main_frame,
        text="Search Student",
        command=searchStudent,
        bg="#2563EB",
        fg="white",
        font=("Arial", 11, "bold"),
        relief=FLAT,
        padx=15,
        pady=8
    ).pack(anchor="w", pady=(0, 15))

def showHighestStudent():
    clearMainFrame()
    createPageTitle("Highest Mark", "Student with the highest overall result")

    output = createOutput()

    if not students:
        output.insert(END, "No student records available.")
        return

    highest = max(students, key=overallTotal)
    output.insert(END, displayStudent(highest))

def showLowestStudent():
    clearMainFrame()
    createPageTitle("Lowest Mark", "Student with the lowest overall result")

    output = createOutput()

    if not students:
        output.insert(END, "No student records available.")
        return

    lowest = min(students, key=overallTotal)
    output.insert(END, displayStudent(lowest))

sidebar = Frame(root, bg="#172554", width=230)
sidebar.pack(side=LEFT, fill=Y)
sidebar.pack_propagate(False)

Label(
    sidebar,
    text="STUDENT\nMANAGER",
    font=("Arial", 20, "bold"),
    bg="#172554",
    fg="white",
    justify=LEFT
).pack(anchor="w", padx=25, pady=(30, 40))

def createNavButton(text, command):
    Button(
        sidebar,
        text=text,
        command=command,
        font=("Arial", 11),
        bg="#172554",
        fg="#CBD5E1",
        activebackground="#263B70",
        activeforeground="white",
        relief=FLAT,
        anchor="w",
        padx=25,
        pady=13,
        cursor="hand2"
    ).pack(fill=X)

createNavButton("Dashboard", showDashboard)
createNavButton("All Students", viewAllStudents)
createNavButton("Individual Student", viewIndividualStudent)
createNavButton("Highest Mark", showHighestStudent)
createNavButton("Lowest Mark", showLowestStudent)

Label(
    sidebar,
    text="",
    bg="#172554"
).pack(expand=True)

createNavButton("Exit", root.destroy)

main_frame = Frame(root, bg="#F4F6FA", padx=30, pady=25)
main_frame.pack(side=RIGHT, fill=BOTH, expand=True)

showDashboard()

root.mainloop()