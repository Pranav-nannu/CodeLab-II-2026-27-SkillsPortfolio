from tkinter import *
from tkinter import messagebox
import os

root = Tk()
root.title("Student Manager")
root.geometry("650x500")

students = []

def loadStudents():
    global students

    file_path = os.path.join(
        os.path.dirname(__file__),
        "studentMarks.txt"
    )

    with open(file_path, "r") as file:
        lines = file.readlines()

    number_of_students = int(lines[0].strip())

    students = []

    for line in lines[1:number_of_students + 1]:
        data = line.strip().split(",")

        student = [
            int(data[0]),
            data[1],
            int(data[2]),
            int(data[3]),
            int(data[4]),
            int(data[5])
        ]

        students.append(student)

def courseworkTotal(student):
    return student[2] + student[3] + student[4]

def overallTotal(student):
    return courseworkTotal(student) + student[5]

def percentage(student):
    return overallTotal(student) / 160 * 100

def studentGrade(student):
    percent = percentage(student)

    if percent >= 70:
        return "A"
    elif percent >= 60:
        return "B"
    elif percent >= 50:
        return "C"
    elif percent >= 40:
        return "D"
    else:
        return "F"

def displayStudent(student):
    output_text.insert(END, "\nStudent Name: " + student[1])
    output_text.insert(END, "\nStudent Number: " + str(student[0]))
    output_text.insert(END, "\nCoursework Total: " + str(courseworkTotal(student)) + "/60")
    output_text.insert(END, "\nExam Mark: " + str(student[5]) + "/100")
    output_text.insert(END, "\nOverall Total: " + str(overallTotal(student)) + "/160")
    output_text.insert(END, "\nOverall Percentage: " + str(round(percentage(student), 2)) + "%")
    output_text.insert(END, "\nGrade: " + studentGrade(student))
    output_text.insert(END, "\n" + "-" * 40 + "\n")

def clearOutput():
    output_text.delete("1.0", END)

def viewAllStudents():
    clearOutput()

    total_percentage = 0

    for student in students:
        displayStudent(student)
        total_percentage += percentage(student)

    average_percentage = total_percentage / len(students)

    output_text.insert(END, "\nCLASS SUMMARY")
    output_text.insert(END, "\nNumber of students: " + str(len(students)))
    output_text.insert(END, "\nAverage percentage: " + str(round(average_percentage, 2)) + "%")

def viewIndividualStudent():
    student_code = student_entry.get()

    clearOutput()

    found = False

    for student in students:
        if str(student[0]) == student_code:
            displayStudent(student)
            found = True
            break

    if not found:
        output_text.insert(
            END,
            "Student not found. Please enter a valid student code."
        )

def showHighestStudent():
    clearOutput()

    highest_student = max(students, key=overallTotal)

    output_text.insert(END, "STUDENT WITH HIGHEST MARK\n")
    displayStudent(highest_student)

def showLowestStudent():
    clearOutput()

    lowest_student = min(students, key=overallTotal)

    output_text.insert(END, "STUDENT WITH LOWEST MARK\n")
    displayStudent(lowest_student)

title_label = Label(
    root,
    text="Student Manager",
    font=("Helvetica", 20, "bold")
)
title_label.pack(pady=10)

menu_frame = Frame(root)
menu_frame.pack(pady=5)

Button(
    menu_frame,
    text="1. View All Students",
    command=viewAllStudents
).grid(row=0, column=0, padx=5, pady=5)

Button(
    menu_frame,
    text="3. Highest Mark",
    command=showHighestStudent
).grid(row=0, column=1, padx=5, pady=5)

Button(
    menu_frame,
    text="4. Lowest Mark",
    command=showLowestStudent
).grid(row=1, column=0, padx=5, pady=5)

search_frame = Frame(root)
search_frame.pack(pady=5)

Label(
    search_frame,
    text="Student Code:"
).pack(side=LEFT, padx=5)

student_entry = Entry(search_frame)
student_entry.pack(side=LEFT, padx=5)

Button(
    search_frame,
    text="2. View Student",
    command=viewIndividualStudent
).pack(side=LEFT, padx=5)

output_text = Text(
    root,
    height=15,
    width=70,
    font=("Courier", 10)
)
output_text.pack(pady=10)

try:
    loadStudents()
except FileNotFoundError:
    messagebox.showerror(
        "File Error",
        "Could not find studentMarks.txt"
    )

root.mainloop()
