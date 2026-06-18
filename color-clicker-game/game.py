from tkinter import *
import random

root = Tk()
root.title("Color Clicker Game")
root.geometry("500x400")

score = 0

colors = [
    "red",
    "blue",
    "green",
    "yellow",
    "orange",
    "purple",
    "pink"
]

def change_color():
    global score

    new_color = random.choice(colors)

    color_button.config(
        bg=new_color,
        activebackground=new_color
    )

    score += 1
    score_label.config(text=f"Score: {score}")

title = Label(
    root,
    text="Click The Color Button!",
    font=("Arial", 18, "bold")
)

title.pack(pady=20)

score_label = Label(
    root,
    text="Score: 0",
    font=("Arial", 14)
)

score_label.pack()

color_button = Button(
    root,
    text="CLICK ME",
    font=("Arial", 18),
    width=15,
    height=3,
    bg="red",
    command=change_color
)

color_button.pack(pady=40)

root.mainloop()
