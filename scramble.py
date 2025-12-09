from tkinter import *
import random

root = Tk(className='Created by Golu Singh')
root.geometry("500x400")

selected_opt = StringVar()
selected_opt.set("e")

lbl = Label(text='Guess the Word', fg='brown', font=("Cursive", 28, "bold"))
lbl.pack()

label_frame = Frame(root)
label_frame.pack(side=TOP, anchor='n', pady=25)

color = ["orange","pink","yellow","lime","violet"]

def shuffle():
    global choice
    words = [
        "mobile", "trip", "survive", "gain", "good", "reviews", "again",
        "high", "service", "slow", "even", "though", "laptop", "full", "house",
        "salad", "come", "us", "seen", "tasty", "alarm", "pulled", "bottle"
    ]
    choice = random.choice(words)
    new = choice.upper()
    chars = list(new)
    random.shuffle(chars)

    z = 0
    l = len(chars)

    while l > z:
        color_choice = random.choice(color)
        msgz = Label(label_frame, text=chars[z], bg=color_choice, height=1, width=3, font=("Courier New", 20, "bold"))
        msgz.pack(side=LEFT, padx=5)
        z += 1

shuffle()

l = Label(text="Enter the word ", font=("Arial",15))
l.pack()

ent = Entry()
ent.configure(width=30, font=("Arial",20))
ent.pack(pady=20)

def clicked():
    val = ent.get()
    val = val.lower()
    low = choice.lower()
    if val == low:
        ans = Label(text='Welldone !! You Guessed it Right', fg='green', font=("Cursive", 18, "bold"))
        ans.pack()
    else:
        new = choice.upper()
        repl = Label(text=f'Wrong !! Correct one is {new}', fg='red', font=("Cursive", 18, "bold"))
        repl.pack()
        

btn = Button(text="Submit", bg='lime', padx=10, pady=5, command=clicked)
btn.pack()

root.mainloop()
