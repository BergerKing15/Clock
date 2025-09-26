from tkinter import *
from tkinter.ttk import *
import tkinter
from time import strftime
import random

root = Tk()
root.title("Clock")

color1="#151515"
color2="#2518DA"


def clock():
    tick = strftime("%H:%M:%S %p")
    label.config(text =tick)
    label.after(1000, clock)

def Random_color(label):
    global color1, color2
    color1="#"+"".join(random.randint(0,9).__str__() for _ in range(6))
    color2="#"+"".join(random.randint(0,9).__str__() for _ in range(6))
    label.configure(foreground = color1, background = color2)

def Random_font(label):
    fonts = ["Arial", "Courier", "Comic Sans MS", "Fixedsys", "MS Sans Serif", "MS Serif", "Symbol", "System", "Times New Roman", "Verdana"]
    label.configure(font = (random.choice(fonts), 60))

randomcolor=tkinter.Button(text="Random Colors",width=15,command=lambda:Random_color(label))
randomfont=tkinter.Button(text="Random Font",width=15,command=lambda:Random_font(label))

label = Label(root, font = ("helvetica", 60), foreground = color1, background = color2)
label.pack(anchor= "center")
randomcolor.pack(side="left")
randomfont.pack(side="right")

clock()
mainloop()