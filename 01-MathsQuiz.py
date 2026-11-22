from tkinter import *
import random
main = Tk()

main.geometry('656x998')
main.resizable(False, False)        #prevent any resizeable changes to the window

main.title("Maths Quiz")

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
    command = ""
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
    command = ""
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
    command = ""
)
hardBtn.place(x = 35, y = 518, width = 466, height = 136)



main.mainloop()