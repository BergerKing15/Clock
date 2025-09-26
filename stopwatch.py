import tkinter as Tkinter
from datetime import datetime
import random

counter=0
running=False
speed=1
color1="#151515"
color2="#2518DA"
color3="#0C0C0C"
color4="#E8D30F"
color5="#8D0FE8"

def counter_label(label):
    def count():
        if running:
            global counter
            hours=counter//3600
            remainder=counter%3600
            minutes=remainder//60
            seconds=remainder%60
            display = f"{hours:02}:{minutes:02}:{seconds:02}"

            label["text"] = display
            label.after(1000, count)
            counter += 1*speed
    count()

def Speed_up(label):
    global speed
    if speed<1:
        speed*=2
    else:
        speed+=1
    label["text"]=f"Speed: {speed}x"

def Slow_down(label):
    global speed
    if speed>1:
        speed-=1
    else:
        speed/=2
    label["text"]=f"Speed: {speed}x"

def Random_color(label):
    global color1,color2,color3,color4,color5
    color1="#"+"".join(random.randint(0,9).__str__() for _ in range(6))
    color2="#"+"".join(random.randint(0,9).__str__() for _ in range(6))
    color3="#"+"".join(random.randint(0,9).__str__() for _ in range(6))
    color4="#"+"".join(random.randint(0,9).__str__() for _ in range(6))
    color5="#"+"".join(random.randint(0,9).__str__() for _ in range(6))
    label.configure(bg=color1,fg=color2)
    stopwatch.configure(bg=color3)
    start.configure(bg=color4,fg=color5)
    stop.configure(bg=color4,fg=color5)
    reset.configure(bg=color4,fg=color5)
    speedup.configure(bg=color4,fg=color5)
    slowdown.configure(bg=color4,fg=color5)
    randomcolor.configure(bg=color4,fg=color5)

def Random_font(label):
    fonts = ["Arial", "Courier", "Comic Sans MS", "Fixedsys", "MS Sans Serif", "MS Serif", "Symbol", "System", "Times New Roman", "Verdana"]
    label.configure(font = (random.choice(fonts), 25))

def Start(label):
    global running
    running=True
    counter_label(label)
    start["state"]="disabled"
    stop["state"]="normal"
    reset["state"]="normal"

def Stop():
    global running
    start["state"]="normal"
    stop["state"]="disabled"
    reset["state"]="normal"
    running=False

def Reset(label):
    global counter
    counter=0
    global speed
    speed=1
    label["text"] = "00:00:00"
    if running == False:
        reset["state"]="disabled"
        label["text"]="Click Start to Start"
    else:
        label["text"]="Starting..."

stopwatch=Tkinter.Tk()
stopwatch.title("Stopwatch")
stopwatch.configure(bg=color3)  
stopwatch.minsize(width=850,height=100)
label=Tkinter.Label(stopwatch,text="Click Start to Start",width=35,fg=color1,bg=color2,font="Verdana 25 bold") 
label.pack()
f=Tkinter.Frame(stopwatch)

start=Tkinter.Button(f,text="Start",width=15,command=lambda:Start(label))
stop=Tkinter.Button(f,text="Pause",width=15,state="disabled",command=Stop)
reset=Tkinter.Button(f,text="Reset",width=15,state="disabled",command=lambda:Reset(label))
speedup=Tkinter.Button(f,text="Speed Up",width=15,command=lambda:Speed_up(label))
slowdown=Tkinter.Button(f,text="Slow Down",width=15,command=lambda:Slow_down(label))
randomcolor=Tkinter.Button(f,text="Random Colors",width=15,command=lambda:Random_color(label))
randomfont=Tkinter.Button(f,text="Random Font",width=15,command=lambda:Random_font(label))

f.pack(anchor="center",pady=5)
start.pack(side="left")
stop.pack(side="left")
reset.pack(side="left")
speedup.pack(side="left")
slowdown.pack(side="left")
randomcolor.pack(side="left")
randomfont.pack(side="left")

stopwatch.mainloop()