import os
import customtkinter as ctk
from tkinter import *
from PIL import ImageTk, Image

main = Tk()

main.geometry("1000x675")
main.title("Student Manager")

def adminClick():
    print("Admin clicked")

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

# ========= Loading Student Data ========= # 
adminImg = Image.open(os.path.join(base, "Frame 36.png")).resize((30, 30), Image.LANCZOS)
admin = ImageTk.PhotoImage(adminImg)

menuImg = Image.open(os.path.join(base, "Frame 35.png")).resize((30, 30), Image.LANCZOS)
menu = ImageTk.PhotoImage(menuImg)

topImg = Image.open(os.path.join(base, "Frame 37.png")).resize((30, 30), Image.LANCZOS)
topView = ImageTk.PhotoImage(topImg)

bottomImg = Image.open(os.path.join(base, "Frame 38.png")).resize((30, 30), Image.LANCZOS)
bottomView = ImageTk.PhotoImage(bottomImg)


# ========= Colors ========= # 

SIDEBAR   = "#1B2540"
WINDOW_BG  = "#EEF1F7"
SECONDARY = "#DEE3F0"
HEADER = "#F6F8FC"
HEADER_FG = "#65728D"

# --- Grades Colors ---
A_BG = "#8BDB73"
A_FG = "#327300"
B_BG = "#C0EA4A"
B_FG = "#567600"
C_BG = "#F7FB79"
C_FG = "#879100"
D_BG = "#FFA150"
D_FG = "#8C4100"
F_BG = "#FB5858"
F_FG = "#930000"

# ========= Main Window ========= # 
main.configure(bg = WINDOW_BG)

sidebar = Frame(main, bg = SIDEBAR, width = 100)
sidebar.pack(side = "left", fill = 'y')

adminBtn = Button(
    sidebar,
    image = admin,
    command = adminClick,
    border = 0,
    activebackground = SIDEBAR,
    bg = SIDEBAR,
    cursor = "hand2"
)
adminBtn.place(x = 34, y = 606)

menuBtn = Button(
    sidebar,
    image = menu,
    command = "",
    border = 0,
    activebackground = SIDEBAR,
    bg = SIDEBAR,
    cursor = "hand2"
)
menuBtn.place(x = 34, y = 116)

topBtn = Button(
    sidebar,
    image = topView,
    command = "",
    border = 0,
    activebackground = SIDEBAR,
    bg = SIDEBAR,
    cursor = "hand2"
)
topBtn.place(x = 34, y = 189)

bottomBtn = Button(
    sidebar,
    image = bottomView,
    command = "",
    border = 0,
    activebackground = SIDEBAR,
    bg = SIDEBAR,
    cursor = "hand2"
)
bottomBtn.place(x = 34, y = 233)


#====================================================================

header = Label(
    main, 
    text = "Student Results",
    font = ('Arial', 24, "bold"),
    bg = WINDOW_BG,
    fg = 'black',
)
header.place(x = 156, y = 18)
desc = Label(
    main,
    text = "Student performance across subjects and exams",
    fg = "#65728D",
)
desc.place(x = 156, y = 62)

#=================================================================

viewBar = ctk.CTkFrame(main, fg_color = SECONDARY, width = 291, height = 56, corner_radius = 12)
viewBar.place(x = 156, y = 101)

select = ctk.CTkFrame(
    viewBar,
    fg_color = 'white',
    width = 134,
    height = 48,
    corner_radius = 14
)
select.place(x = 7, y = 4)

allstd = Label(
    viewBar, 
    text = "All Students",
    font = ('Arial', 12),
    bg = 'white',
    fg = 'black',
)
allstd.place(x = 30, y = 19, width = 86, height = 18)
indistd = Label(
    viewBar, 
    text = "Individual View",
    font = ('Arial', 12),
    bg = SECONDARY,
    fg = 'black',
)
indistd.place(x = 154, y = 19, width = 107, height = 18)

#=================================================================

studentManager = ctk.CTkFrame(
    main, 
    fg_color = "#FFFFFF", 
    bg_color = WINDOW_BG, 
    width = 791, 
    height = 484, 
    corner_radius = 14
)
studentManager.place(x = 156, y = 180)

#===================================================================

dataColumn = ctk.CTkFrame(
    studentManager, 
    width = 792, 
    height = 70, 
    fg_color = HEADER, 
    corner_radius = 14,
    background_corner_colors = (WINDOW_BG, WINDOW_BG, HEADER, HEADER),
)
dataColumn.place(x = 0, y = 0)

bottomLine = Frame(studentManager, bg = "#8197C5", width = 791, height = 1)
bottomLine.place(x = 0, y = 70)

stdID = Label(
    studentManager,
    text = "Student ID",
    font = ('Arial', 12, 'bold'),
    bg = HEADER,
    fg = HEADER_FG,
)
stdID.place(x = 17, y = 22, width = 109, height = 20)

stdName = Label(
    studentManager,
    text = "Name",
    font = ('Arial', 12, 'bold'),
    bg = HEADER,
    fg = HEADER_FG,
)
stdName.place(x = 146, y = 22, width = 109, height = 20)

stdTotal = Label(
    studentManager,
    text = "Total",
    font = ('Arial', 12, 'bold'),
    bg = HEADER,
    fg = HEADER_FG,
)
stdTotal.place(x = 277, y = 22, width = 109, height = 20)

stdExam = Label(
    studentManager,
    text = "Exam Results",
    font = ('Arial', 12, 'bold'),
    bg = HEADER,
    fg = HEADER_FG,
)
stdExam.place(x = 406, y = 22, width = 109, height = 20)

stdPerc = Label(
    studentManager,
    text = "Percentage",
    font = ('Arial', 12, 'bold'),
    bg = HEADER,
    fg = HEADER_FG,
)
stdPerc.place(x = 535, y = 22, width = 109, height = 20)

stdGrade = Label(
    studentManager,
    text = "Grade",
    font = ('Arial', 12, 'bold'),
    bg = HEADER,
    fg = HEADER_FG,
)
stdGrade.place(x = 665, y = 22, width = 109, height = 20)

#=============================================================================

stdFrame = Frame(
    studentManager,
    bg = "#FFFFFF",
)
stdFrame.place(x = 0, y = 64, width = 791, height = 51)
bottomLine = Frame(stdFrame, bg = "#EDEDED", width = 791, height = 1)
bottomLine.place(x = 0, y = 50)

stdIDVal = Label(
    stdFrame,
    text = "1234",
    font = ('Arial', 12),
    bg = "white",
    fg = HEADER_FG,
)
stdIDVal.place(x = 16, y = 18, width = 109, height = 20)

stdNameVal = Label(
    stdFrame,
    text = "John Micheal",
    font = ('Arial', 12),
    bg = "white",
    fg = HEADER_FG,
    anchor = 'w'
)
stdNameVal.place(x = 176, y = 18, width = 109, height = 20)

stdTotalVal = Label(
    stdFrame,
    text = "30",
    font = ('Arial', 12),
    bg = 'white',
    fg = HEADER_FG,
)
stdTotalVal.place(x = 277, y = 18, width = 109, height = 20)

stdExamVal = Label(
    stdFrame,
    text = "50",
    font = ('Arial', 12),
    bg = 'white',
    fg = HEADER_FG,
)
stdExamVal.place(x = 406, y = 18, width = 109, height = 20)

stdPercVal = Label(
    stdFrame,
    text = "50%",
    font = ('Arial', 12),
    bg = 'white',
    fg = HEADER_FG,
)
stdPercVal.place(x = 535, y = 18, width = 109, height = 20)

stdGradeVal = ctk.CTkLabel(
    stdFrame,
    text = "A",
    font = ('Arial', 15, 'bold'),
    fg_color = A_BG,
    text_color = A_FG,
    corner_radius = 25, 
    width = 55, 
    height = 21,
)
stdGradeVal.place(x = 692, y = 18)

main.mainloop()

print(students)
print(count)