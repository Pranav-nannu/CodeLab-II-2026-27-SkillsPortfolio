from tkinter import *
from tkinter import messagebox
import random
import os

root = Tk()
root.title("Alexa - Tell Me a Joke")
root.geometry("700x650")
root.minsize(600, 500)
root.configure(bg="#17152B")

BACKGROUND = "#17152B"
CARD = "#25213F"
PURPLE = "#8B5CF6"
LIGHT_PURPLE = "#A78BFA"
WHITE = "#FFFFFF"
GREY = "#B8B5CC"
GREEN = "#4ADE80"

jokes = []
setup = ""
punchline = ""

def loadJokes():
    global jokes

    file_path = os.path.join(
        os.path.dirname(__file__),
        "randomJokes.txt"
    )

    try:
        with open(file_path, "r") as file:
            jokes = file.readlines()

    except FileNotFoundError:
        messagebox.showerror(
            "File Error",
            "randomJokes.txt could not be found."
        )

def randomJoke():
    global setup, punchline
    if not jokes:
        joke_label.config(text="No jokes available.")
        return

    joke = random.choice(jokes)

    parts = joke.strip().split("?", 1)

    if len(parts) != 2:
        joke_label.config(text="This joke is not formatted correctly.")
        return

    setup = parts[0] + "?"
    punchline = parts[1].strip()

    joke_label.config(text=setup)
    punchline_label.config(text="🤔 Ready for the punchline?")
    status_label.config(
        text="Your joke is ready!",
        fg=LIGHT_PURPLE
    )
    show_button.config(state=NORMAL)

def showPunchline():
    if punchline:
        punchline_label.config(
            text=punchline,
            fg=GREEN
        )

        status_label.config(
            text="Hope that made you laugh!",
            fg=GREEN
        )

main_frame = Frame(root, bg=BACKGROUND)
main_frame.pack(fill=BOTH, expand=True, padx=35, pady=25)

Label(
    main_frame,
    text="ALEXA",
    font=("Arial", 13, "bold"),
    bg=BACKGROUND,
    fg=LIGHT_PURPLE
).pack(pady=(10, 3))

Label(
    main_frame,
    text="Tell Me a Joke!",
    font=("Arial", 29, "bold"),
    bg=BACKGROUND,
    fg=WHITE
).pack(pady=5)

Label(
    main_frame,
    text="Need a laugh? Let Alexa brighten your day.",
    font=("Arial", 11),
    bg=BACKGROUND,
    fg=GREY
).pack(pady=(0, 25))

joke_card = Frame(
    main_frame,
    bg=CARD,
    padx=25,
    pady=25
)
joke_card.pack(fill=BOTH, expand=True, padx=20)

Label(
    joke_card,
    text="YOUR JOKE",
    font=("Arial", 11, "bold"),
    bg=CARD,
    fg=LIGHT_PURPLE
).pack(pady=(5, 15))

joke_label = Label(
    joke_card,
    text="Click the button below to hear a joke!",
    font=("Arial", 17, "bold"),
    bg=CARD,
    fg=WHITE,
    wraplength=480,
    justify=CENTER
)
joke_label.pack(pady=15)

Label(
    joke_card,
    text="PUNCHLINE",
    font=("Arial", 10, "bold"),
    bg=CARD,
    fg=GREY
).pack(pady=(15, 5))

punchline_label = Label(
    joke_card,
    text="The punchline will appear here...",
    font=("Arial", 13),
    bg=CARD,
    fg=GREY,
    wraplength=480,
    justify=CENTER
)
punchline_label.pack(pady=10)

status_label = Label(
    main_frame,
    text="Ready when you are!",
    font=("Arial", 10),
    bg=BACKGROUND,
    fg=GREY
)
status_label.pack(pady=12)

button_frame = Frame(main_frame, bg=BACKGROUND)
button_frame.pack(pady=10)

joke_button = Button(
    button_frame,
    text="TELL ME A JOKE",
    command=randomJoke,
    font=("Arial", 11, "bold"),
    bg=PURPLE,
    fg=WHITE,
    activebackground=LIGHT_PURPLE,
    activeforeground=WHITE,
    relief=FLAT,
    cursor="hand2",
    padx=20,
    pady=12
)
joke_button.pack(side=LEFT, padx=8)

show_button = Button(
    button_frame,
    text="SHOW PUNCHLINE",
    command=showPunchline,
    font=("Arial", 11, "bold"),
    bg="#3B3560",
    fg=WHITE,
    activebackground="#51467D",
    activeforeground=WHITE,
    relief=FLAT,
    cursor="hand2",
    padx=20,
    pady=12,
    state=DISABLED
)
show_button.pack(side=LEFT, padx=8)

quit_button = Button(
    main_frame,
    text="Exit Application",
    command=root.destroy,
    font=("Arial", 10),
    bg=BACKGROUND,
    fg=GREY,
    activebackground=BACKGROUND,
    activeforeground=WHITE,
    relief=FLAT,
    cursor="hand2"
)
quit_button.pack(pady=12)

loadJokes()

root.mainloop()