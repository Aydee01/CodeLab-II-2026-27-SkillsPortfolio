import os
import customtkinter as ctk
from tkinter import *
from PIL import ImageTk, Image

main = Tk()

main.geometry("1000x675")
main.title("Student Manager")

def getGrade(percent):
    if percent >= 70:
        return "A", A_FG, A_BG
    elif percent >= 60:
            return "B", B_FG, B_BG
    elif percent >= 50:
            return "C", C_FG, C_BG
    elif percent >= 40:
            return "D", D_FG, D_BG
    else:
          return "F", F_FG, F_BG

def getPercent(data):
     course_sum = data["mark1"] + data["mark2"] + data["mark3"]
     percent = (data["total"] + course_sum) / 160 * 100
     return percent


def addRow(studentId, data):
    row = Frame(rowsFrame, bg = "#FFFFFF", width = 775, height = 51)
    row.pack()

    # divider line at the bottom of each row
    Frame(row, bg = "#EDEDED", height = 1).place(x = 0, y = 50, relwidth = 1)

    course_sum = data["mark1"] + data["mark2"] + data["mark3"]
    percent = getPercent(data)
    letter, fg, bg = getGrade(percent)

    def cell(text, x, anchor = "center"):
        Label(
            row, 
            text = text, 
            font = ('Arial', 12),
            bg = "white", 
            fg = HEADER_FG, 
            anchor = anchor
        ).place(x = x, y = 18, width = 109, height = 20)

    cell(studentId, 16)
    cell(data["name"], 146, anchor = "w")
    cell(course_sum, 277)
    cell(data["total"], 406)
    cell(f"{percent:.0f}%", 535)


    ctk.CTkLabel(
        row, 
        text = letter, 
        font = ('Arial', 15, 'bold'),
        fg_color = bg, 
        text_color = fg,
        corner_radius = 25, 
        width = 55, 
        height = 21,
    ).place(x = 692, y = 15)

def loadStudent(index):
    global currentIndex
    currentIndex = index % len(ids)          # wraps around with the arrows
    sid = ids[currentIndex]
    d = students[sid]

    percent = getPercent(d)
    letter, fg, bg = getGrade(percent)

    idVal.config(text = sid)
    nameVal.config(text = d["name"])
    sub1Val.config(text = d["mark1"])
    sub2Val.config(text = d["mark2"])
    sub3Val.config(text = d["mark3"])
    totalVal.config(text = d["mark1"] + d["mark2"] + d["mark3"])
    examVal.config(text = f'{d["total"]}/100')
    percVal.config(text = f"{percent:.0f}%")
    totalmarksVal.config(text = f"{d['total'] + d['mark1'] + d['mark2'] + d['mark3']} / 160")
    gradeIcon.configure(text = letter, fg_color = bg, text_color = fg)

def showAll():
    individualView.place_forget()
    allView.place(x = 0, y = 0)
    setActiveTab("all")

def showIndividual():
    allView.place_forget()
    individualView.place(x = 0, y = 0)
    loadStudent(currentIndex)
    setActiveTab("individual")

def setActiveTab(tab):
    if tab == "all":
        select.place(x = 7, y = 4)
        allstd.config(bg = "white")
        indistd.config(bg = SECONDARY)
    else:
        select.place(x = 143, y = 4)
        allstd.config(bg = SECONDARY)
        indistd.config(bg = "white")
    # keep the text on top of the pill
    allstd.lift()
    indistd.lift()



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


totalStudents = len(students)
avgTotalPercent = sum(getPercent(i) for i in students.values()) / totalStudents 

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
    command = "",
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
    cursor = 'hand2'
)
allstd.place(x = 30, y = 19, width = 86, height = 18)
indistd = Label(
    viewBar, 
    text = "Individual View",
    font = ('Arial', 12),
    bg = SECONDARY,
    fg = 'black',
    cursor = 'hand2'
)
indistd.place(x = 154, y = 19, width = 107, height = 18)

totalStd = Label(
    main,
    text = "Total Students:",
    font = ('Arial', 12),
    bg = WINDOW_BG,
    fg = 'black',
)
totalStd.place(x = 746, y = 124,)

avgPercent = Label(
    main,
    text = "Avg. Percentage:",
    font = ('Arial', 12),
    bg = WINDOW_BG,
    fg = 'black',
)
avgPercent.place(x = 746, y = 152,)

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

#=============================================================================

allView = Frame(
     studentManager,
     bg = "white",
     width = 791,
     height = 484,
)
allView.place(x = 0, y = 0)

#===================================================================

dataColumn = ctk.CTkFrame(
    allView, 
    width = 792, 
    height = 70, 
    fg_color = HEADER, 
    corner_radius = 14,
    background_corner_colors = (WINDOW_BG, WINDOW_BG, HEADER, HEADER),
)
dataColumn.place(x = 0, y = 0)

bottomLine = Frame(allView, bg = "#8197C5", width = 791, height = 1)
bottomLine.place(x = 0, y = 70)

stdID = Label(
    allView,
    text = "Student ID",
    font = ('Arial', 12, 'bold'),
    bg = HEADER,
    fg = HEADER_FG,
)
stdID.place(x = 17, y = 22, width = 109, height = 20)

stdName = Label(
    allView,
    text = "Name",
    font = ('Arial', 12, 'bold'),
    bg = HEADER,
    fg = HEADER_FG,
)
stdName.place(x = 146, y = 22, width = 109, height = 20)

stdTotal = Label(
    allView,
    text = "Total",
    font = ('Arial', 12, 'bold'),
    bg = HEADER,
    fg = HEADER_FG,
)
stdTotal.place(x = 277, y = 22, width = 109, height = 20)

stdExam = Label(
    allView,
    text = "Exam Results",
    font = ('Arial', 12, 'bold'),
    bg = HEADER,
    fg = HEADER_FG,
)
stdExam.place(x = 406, y = 22, width = 109, height = 20)

stdPerc = Label(
    allView,
    text = "Percentage",
    font = ('Arial', 12, 'bold'),
    bg = HEADER,
    fg = HEADER_FG,
)
stdPerc.place(x = 535, y = 22, width = 109, height = 20)

stdGrade = Label(
    allView,
    text = "Grade",
    font = ('Arial', 12, 'bold'),
    bg = HEADER,
    fg = HEADER_FG,
)
stdGrade.place(x = 665, y = 22, width = 109, height = 20)

#=============================================================================

rowsFrame = ctk.CTkScrollableFrame(
    allView,
    fg_color = "#FFFFFF",
    width = 775,
    height = 405,
    corner_radius = 0,
)
rowsFrame.place(x = 0, y = 72)

for studentId, data in students.items():
    addRow(studentId, data)

totalStd.config(text = f"Total Students: {totalStudents}")
avgPercent.config(text = f"Avg. Percentage: {avgTotalPercent:.0f}%")

#=============================================================================

individualView = Frame(
     studentManager,
     bg = "white",
     width = 791,
     height = 484,
)
# individualView.place(x = 0, y =0)

dataColumn = ctk.CTkFrame(
    individualView,
    width = 792, 
    height = 70, 
    fg_color = HEADER, 
    corner_radius = 14,
    background_corner_colors = (WINDOW_BG, WINDOW_BG, HEADER, HEADER),
)
dataColumn.place(x = 0, y = 0)

prevBtn = Button(
    individualView,
    text = "◀",
    font = ('Arial', 14),
    command = lambda: loadStudent(currentIndex - 1),
    border = 0,
    bg = HEADER,
    fg = HEADER_FG,
    activebackground = HEADER,
    activeforeground = "#1B2540",
    cursor = "hand2"
)
prevBtn.place(x = 690, y = 18)

nextBtn = Button(
    individualView,
    text = "▶",
    font = ('Arial', 14),
    command = lambda: loadStudent(currentIndex + 1),
    border = 0,
    bg = HEADER,
    fg = HEADER_FG,
    activebackground = HEADER,
    activeforeground = "#1B2540",
    cursor = "hand2"
)
nextBtn.place(x = 735, y = 18)

bottomLine = Frame(individualView, bg = "#8197C5", width = 791, height = 1)
bottomLine.place(x = 0, y = 70)

ids = list(students.keys())
currentIndex = 0

idVal = Label(individualView, font = ('Arial', 12, 'bold'), bg = HEADER, fg = HEADER_FG, anchor = 'w')
nameVal = Label(individualView, font = ('Arial', 12, 'bold'), bg = HEADER, fg = HEADER_FG, anchor = 'w')

sub1Val = Label(individualView, font = ('Arial', 12, 'bold'),bg = "white", fg = HEADER_FG)
sub2Val = Label(individualView, font = ('Arial', 12, 'bold'),bg = "white", fg = HEADER_FG)
sub3Val = Label(individualView, font = ('Arial', 12, 'bold'),bg = "white", fg = HEADER_FG)
totalVal = Label(individualView, font = ('Arial', 12, 'bold'),bg = "white", fg = HEADER_FG)
examVal = Label(individualView, font = ('Arial', 12, 'bold'),bg = "white", fg = HEADER_FG)

idVal.place(x = 129, y = 22, width = 109, height = 20)
nameVal.place(x = 369, y = 22, width = 150, height = 20)

sub1Val.place(x = 187, y = 167, width = 109, height = 20)
sub2Val.place(x = 187, y = 207, width = 109, height = 20)
sub3Val.place(x = 187, y = 247, width = 109, height = 20)
totalVal.place(x = 187, y = 306, width = 109, height = 20)
examVal.place(x = 187, y = 355, width = 109, height = 20)

idtxt = Label(individualView, text = "Student ID:", font = ('Arial', 12, 'bold'), bg = HEADER, fg = HEADER_FG, anchor = "w")
nametxt = Label(individualView, text = "Name:", font = ('Arial', 12, 'bold'), bg = HEADER, fg = HEADER_FG, anchor = "w")

sub1txt = Label(individualView, text = "Subject 1:", font = ('Arial', 12, 'bold'),bg = "white", fg = HEADER_FG, anchor = "w")
sub2txt = Label(individualView, text = "Subject 2:", font = ('Arial', 12, 'bold'),bg = "white", fg = HEADER_FG, anchor = "w")
sub3txt = Label(individualView, text = "Subject 3:", font = ('Arial', 12, 'bold'),bg = "white", fg = HEADER_FG, anchor = "w")
totaltxt = Label(individualView, text = "Total", font = ('Arial', 12, 'bold'),bg = "white", fg = HEADER_FG, anchor = "w")
examtxt = Label(individualView, text = "Exam Results", font = ('Arial', 12, 'bold'),bg = "white", fg = HEADER_FG, anchor = "w")

idtxt.place(x = 17, y = 22, width = 109, height = 20)
nametxt.place(x = 277, y = 22, width = 89, height = 20)

sub1txt.place(x = 95, y = 167, width = 109, height = 20)
sub2txt.place(x = 95, y = 207, width = 109, height = 20)
sub3txt.place(x = 95, y = 247, width = 109, height = 20)
totaltxt.place(x = 95, y = 306, width = 109, height = 20)
examtxt.place(x = 95, y = 355, width = 109, height = 20)

statsBox = ctk.CTkFrame(
     individualView,
     width = 270,
     height = 312,
     corner_radius = 14,
     fg_color = HEADER,
     border_color = "#8197C5",
     border_width = 1
)
statsBox.place(x = 441, y = 91)

gradeIcon = ctk.CTkLabel(
     statsBox, 
     font = ('Arial', 60, 'bold'),
     width = 170, 
     height = 124, 
     corner_radius = 20
)
gradeIcon.place(x = 50, y = 61)

courseHeader = Label(individualView, text = "Course Overview", font = ('Arial', 24, 'bold'), bg = 'white', fg = "#353535", anchor = 'w')
gradeHeader = Label(statsBox, text = "Grade", font = ('Arial', 24, 'bold'), bg = HEADER, fg = "#353535", anchor = 'w')

courseHeader.place(x = 95, y = 109)
gradeHeader.place(x = 21, y = 9)

totalmarkstxt = Label(statsBox, text = "Total Marks", font = ('Arial', 12, 'bold'),bg = HEADER, fg = HEADER_FG, anchor = "w")
totalmarkstxt.place(x = 44, y = 205)

percenttxt = Label(statsBox, text = "Percentage", font = ('Arial', 12, 'bold'),bg = HEADER, fg = HEADER_FG, anchor = "w")
percenttxt.place(x = 44, y = 236)

totalmarksVal = Label(statsBox, font = ('Arial', 12, 'bold'),bg = HEADER, fg = HEADER_FG, anchor = 'e')
totalmarksVal.place(x = 136, y = 205, width = 89)

percVal = Label(statsBox, font = ('Arial', 12, 'bold'),bg = HEADER, fg = HEADER_FG, anchor = 'e')
percVal.place(x = 135, y = 236, width = 89)

allstd.bind("<Button-1>", lambda e: showAll())
indistd.bind("<Button-1>", lambda e: showIndividual())

main.mainloop()

print(students)
print(count)