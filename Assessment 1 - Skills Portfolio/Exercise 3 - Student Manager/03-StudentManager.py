import os
import random
import customtkinter as ctk
from tkinter import *

main = Tk()

main.geometry("1000x675")
main.title("Student Manager")

# ========= Loading Student Data ========= # 

students = {}

base = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(base, "studentMarks.txt")) as file:
    count = int(file.readline())
    for line in file:
        line = line.strip()
        if not line:
            continue
        studentId, name, a, b, c, total =  line.split(",")
        students[int(studentId)] = {
            "name": name,
            "mark1": int(a),
            "mark2": int(b),
            "mark3": int(c),
            "total": int(total),
        }


# ========= Colors ========= # 

SIDEBAR   = "#1B2540"
WINDOW_BG  = "#EEF1F7"
SECONDARY = "#DEE3F0"

# ========= Main Window ========= # 

sidebar = Frame(main, bg = SIDEBAR, width = 109)
sidebar.pack(side = "left", fill = 'y')

main.configure(bg = WINDOW_BG)

main.mainloop()

print(students)
print(count)