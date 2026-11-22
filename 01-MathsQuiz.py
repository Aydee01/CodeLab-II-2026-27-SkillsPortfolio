from tkinter import *
import random
main = Tk()

main.geometry('656x998')
main.resizable(False, False)        #prevent any resizeable changes to the window

main.title("Maths Quiz")

def currentFrame(frame):
    frame.tkraise()

def quizStart(level):
    global difficulty, score
    difficulty = level
    score = 0

    feedbackText.config(text = "")
    questionCount.config(text = "Question 1 of 10")
    scoreValue.config(text = score)
    questionBar.config(font = ('Arial', 24, "bold"))
    title.config(text = f"Difficulty: {level}")
    
    currentFrame(qMenu)

# ========= Variables ========= # 

difficulty = ""
score = 0
num1 = 0
num2 = 0
operation = ""

# ========= Header ========= #

frame1 = Frame(main, bg = "#2461AF")                    #create header to show the current page the user is on
frame1.place(x=0, y = 0, width = 656, height = 105)
title = Label(
    frame1, 
    text = "Maths Quiz", 
    font = ('Inter', 54, "bold"), 
    fg = "#FFFFFF", 
    bg = "#2461AF", 
    justify = "center",
)
title.pack()


# ========= Main Menu Page ========= #

menu = Frame(main, bg = "#2461AF")                      #main frame where the user is given the option to pick their preferred difficulty
menu.place(x = 62, y = 156, width = 535, height = 734)


# --- Buttons For Selecting Quiz Difficulty ---
easyBtn = Button(                                         
    menu, 
    text = "Easy", 
    font = ('Arial', 24, "bold"), 
    fg = "#FFFFFF", 
    bg = "#80BC53", 
    border = 0,
    activebackground = "#96B87D",
    activeforeground = "#FFFFFF",
    command = lambda: quizStart("Easy")
)
easyBtn.place(x = 35, y = 199, width = 466, height = 136)

mediBtn = Button(
    menu, 
    text = "Medium", 
    font = ('Arial', 24, "bold"), 
    fg = "#FFFFFF", 
    bg = "#E4E46A",
    border = 0,
    activebackground = "#E4E486",
    activeforeground = "#FFFFFF",
    command = lambda: quizStart("Medium")
)
mediBtn.place(x = 35, y = 359, width = 466, height = 136)

hardBtn = Button(
    menu, 
    text = "Hard", 
    font = ('Arial', 24, "bold"), 
    fg = "#FFFFFF", 
    bg = "#F36C3A",
    border = 0,
    activebackground = "#EE8058",
    activeforeground = "#FFFFFF",
    command = lambda: quizStart("Hard")
)
hardBtn.place(x = 35, y = 518, width = 466, height = 136)

# ========= Quiz Page ========= 

qMenu = Frame(main, bg = "#2461AF")
qMenu.place(x = 62, y = 156, width = 535, height = 734)

questionCount = Label(
    qMenu, 
    text = "Question 1 of 10",
    font = ('Arial', 18, "bold"),
    fg = "#353535", 
)
questionCount.place(x = 31, y = 11, width = 470, height = 29)

scoreArea = Frame(qMenu, bg = "#2B466B")
scoreArea.place(x = 31, y = 63, width = 471, height = 68)
scoreBar = Label(
    scoreArea, 
    text = "Score:", 
    font = ('Arial', 24, "bold" ), 
    bg = "#d9d9d9", 
    fg = "#353535", 
    anchor = 'w', 
    padx = 15
)
scoreBar.place(x = 9, y = 7, width = 452, height = 53)
scoreValue = Label(
    scoreArea, 
    text = score, 
    font = ('Arial', 24, "bold"), 
    bg = "#d9d9d9",
    fg = "#353535", 
)
scoreValue.place(x = 370, y = 13, width = 90, height = 41)

questionBar = Label(
    qMenu, 
    text = f"{num1} {operation} {num2} = ?",
    font = ('Arial', 0, "bold"),
    bg = "#d9d9d9",
    fg = "#353535", 
)
questionBar.place(x = 32, y = 144, width = 472, height = 199)


answerBar = Label(
    qMenu, 
    bg = "#d9d9d9",
    fg = "#353535", 
)
answerBar.place(x = 32, y = 376, width = 472, height = 82)
answerValue = Entry(
    qMenu, 
    bg = "#d9d9d9",
    border = 0,
    font = ('Arial', 32, "bold"),
)
answerValue.place(x = 47, y = 376, width = 457, height = 82)

feedbackText = Label(
    qMenu, 
    text = "", 
    font = ('Arial', 18, "bold"),
    bg = "#2461AF",
    anchor = 'w',
)
feedbackText.place(x = 32, y = 481, width = 470, height = 29)

submitBtn = Button(
    qMenu,
    text = "Submit",
    font = ('Arial', 24, "bold"),
    fg = "#FFFFFF",
    bg = "#679EE6",
    border = 0,
    activebackground = "#8FB2E0",
    activeforeground = "#FFFFFF",
    command = ""
)
submitBtn.place(x = 151, y = 524, width = 229, height = 66)

currentFrame(menu)                                                  #puts the main menu at the very beginning
main.mainloop()