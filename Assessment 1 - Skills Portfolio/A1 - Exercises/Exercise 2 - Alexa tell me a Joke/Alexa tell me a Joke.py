from tkinter import *
import random
import os

root = Tk()
root.title("Alexa tell me a Joke")
root.geometry("400x300")

title_label = Label(
    root,
    text="Alexa Tell Me a Joke!",
    font=("Helvetica", 18, "bold")
)
title_label.pack(pady=15)



jokes = []
setup = ""
punchline = ""

def loadJokes():
    global jokes

    file_path = os.path.join(os.path.dirname(__file__), "randomJokes.txt")

    with open(file_path, "r") as file:
        jokes = file.readlines()

def tell_joke():
    with open("randomJokes.txt", "r") as file:
        jokes = file.readlines()
    joke = random.choice(jokes)
    joke_label.config(text=joke)

joke_label = Label(root, text="")
joke_label.pack(pady=15)



def randomJoke():
    global setup, punchline

    joke = random.choice(jokes)

    parts = joke.split("?", 1)

    setup = parts[0] + "?"
    punchline = parts[1].strip()

    joke_label.config(text=setup)
    punchline_label.config(text="")

def showPunchline():
    punchline_label.config(text=punchline)

punchline_label = Label(root, text="")
punchline_label.pack(pady=15)

joke_button = Button(
    root,
    text="Alexa tell me a Joke",
    command=randomJoke
)
joke_button.pack(pady=5)


punchline_button = Button(
    root,
    text="Show Punchline",
    command=showPunchline
)
punchline_button.pack(pady=5)

quit_button = Button(
    root,
    text="Quit",
    command=root.destroy
)
quit_button.pack(pady=5)

loadJokes()

root.mainloop()