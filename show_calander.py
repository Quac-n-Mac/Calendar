from tkinter import *
from datetime import datetime
import calendar

gui = Tk()
gui.geometry("500x300")
gui.config(bg="DeepSkyBlue")

def show_calander():
    fetch_year = " "
    if fetch_year == " ":
        fetch_year = datetime.now().year
        year.insert(0, fetch_year)
    else:
        fetch_year = int(year.get())
    gui2 = Tk()
    gui2.geometry("500x500")
    gui2.config(bg="DeepSkyBlue")
    calander_content = calendar.calendar(fetch_year)
    months = Label(gui2,text=calander_content, font=("Consolas",10), justify=LEFT, bd=2, relief=SOLID)
    months.pack(padx=20, pady=10)
    gui2.mainloop()

title = Label(gui, text="Calander App", font=("arial", 32), bg="DeepSkyBlue", fg="white")
year_label = Label(gui, text="Enter a year below:", font=("arial", 16), bg="DeepSkyBlue", fg="white")
year = Entry(gui, font=("arial", 12))
show = Button(gui, text="Show Calander 📅", font=("arial", 10), command=show_calander)
close = Button(gui, text="Quit", font=("arial", 10), command=gui.quit)
title.pack(pady=5)
year_label.pack(pady=3)
year.pack(pady=5)
show.pack(pady=10)
close.pack(padx=(0,450), pady=(77, 0))

gui.mainloop()