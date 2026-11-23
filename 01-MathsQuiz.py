from tkinter import *
import random
main = Tk()

main.geometry('656x998')
main.resizable(False, False)        #prevent any resizeable changes to the window

main.title("Maths Quiz")

def currentFrame(frame):            #changes the current page accordingly
    frame.tkraise()

def quizStart(level):
    global difficulty, score, count, attempt, firstTry, secondTry               #get the variables needed foor initializing the quiz
    difficulty = level                                                          #depending on the user's selected difficulty, sets the whole quiz's difficulty accordingly
    count = 1
    score = 0
    attempt = 1
    firstTry = 0
    secondTry = 0
    sizes = {"Easy": 85, "Medium": 65, "Hard": 45}                              #key value pair giving a difficulty its appropriate size according to the amount of digits 

    feedbackText.config(text = "")                                              #set all display texts to a default value at the beginning of the quiz
    questionCount.config(text = "Question 1 of 10")
    scoreValue.config(text = score)
    questionBar.config(font = ('Arial', sizes[level], "bold"))                  #have the question displayed accordingly depending on the difficulty; since Hard involves 4 digits, lower size vice versa
    title.config(text = f"Difficulty: {level}")
    
    currentFrame(qMenu)
    displayProblem()

def randomInt():                                        #function to generate random numbers at a certain range
    if difficulty == "Easy":                            #Easy difficulty will only generate single digit integers
        return random.randint(1, 9)                             
    elif difficulty == "Medium":                        #Medium generates only two digits integers 
        return random.randint(10, 99)
    elif difficulty == "Hard":                          #Hard generates only four digit integers
        return random.randint(1000, 9999)

def decideOperation():                                  #Function that randomly picks an operation 
    return random.choice(["+", "-"])                    

def displayProblem():                                   #Creates the randomised quiz based on the difficulty chosen
    global num1, num2, operation, answer
    num1 = randomInt()                                  #applies a random number using the randomint function for both num variables
    num2 = randomInt()
    operation = decideOperation()                       #picks either operations in the decideoperation function 

    if operation == "+":                                #finds the answer to the given quiz based on the numbers and operations randomly chosen
        answer = num1 + num2
    else:
        answer = num1 - num2
    questionBar.config(text = f"{num1} {operation} {num2} = ?")     #sets the display text as the given problem that was made

def submit():                                           #gets user answer and checks whther it's a number or if anything was inputted
    global guess
    try:                                                #checks if the answer given is a number
        guess = int(answerValue.get())                  
    except ValueError:                                  #if the the given answer isn't a number, prompts user to enter a number
        answerValue.delete(0, END)                      
        feedbackText.config(text = "Enter a number!", fg = "#B5322A")
        return
    isCorrect()                                         #calls the iscorrect function to check if the given answer is right

def isCorrect():
    global attempt, score, count, firstTry, secondTry
    if guess == answer:                                 #checks whether the guess of the user is the correct answer
        if attempt == 1:                                #if the user is answering on their first attempt they are given 10 points and gets recorded as a first try guess
            score += 10
            firstTry += 1
        elif attempt == 2:                              #if the user is answering on their second attempt they are given 5 points and gets recorded as a second try guess
            score += 5
            secondTry += 1
        scoreValue.config(text = score)                 #after the user gets a correct answer their score gets updated and are given a response that their answer was correct
        feedbackText.config(text = "Correct!", fg = "#81B956")
        nextQuestion()                                  #displays the next questions by generating new random problems
    elif attempt == 1:                                  #if the user's first attempt was wrong they are given another chance and prompted a response that their answer was wrong
        attempt = 2                                 
        answerValue.delete(0, END)                      #deletes user's inmitial input in the entry field when their first answer is wrong
        feedbackText.config(text = "Wrong, Try Again!", fg = "#B5322A")
    else:                                               #after the user exhausts two attempts they are given the next problem
        feedbackText.config(text = "Wrong again, try the next question.", fg = "#B5322A")
        nextQuestion()                                  #displays the next questions by generating new random problems

    if count == 11:
        displayResults()

def nextQuestion():
    global attempt, count 
    attempt = 1                                         #sets the user's attempt back to 1 as it is their first attempt on a new question
    count += 1                                          #increases count to signify another question

    questionCount.config(text = f"Question {count} of 10")
    answerValue.delete(0, END)
    displayProblem()                                    #displays the new problem

def displayResults():
    global score, firstTry, secondTry
    if score == 100:                                    #gives feedback on user's performance
        message.config(text = "Congratulations! You've\ngotten a perfect score!")
    elif score >= 50:
        message.config(text = "Good job! Keep practising!")
    elif score == 0:
        message.config(text = "Wow, were you\npurposely trying to fail?")
    else:
        message.config(text = "Keep trying, you'll get there!")
    
    scoreTxtValue.config(text = score)                  #Displays the user's stats 
    title.config(text = "Results!")
    firstTryValue.config(text = firstTry)
    secondTryValue.config(text = secondTry)
    rMenu.tkraise()

def tryAgain():                                         #Returns the user back into the main menu
    title.config(text = "Maths Quiz")
    currentFrame(menu)


# ========= Variables ========= # 

difficulty = ""
score = 0
num1 = 0
num2 = 0
guess = 0
firstTry = 0
secondTry = 0
count = 1
answer = 0
operation = ""
attempt = 1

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

message = Label(
    menu, 
    text = "Select Your Difficulty", 
    font = ('Arial', 32, "bold"),
    bg = "#d9d9d9",
    fg = "#353535",
)
message.place(x = 44, y = 58, width = 452, height = 86)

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

qMenu = Frame(main, bg = "#2461AF")                     #Frame where the whole quiz takes place in
qMenu.place(x = 62, y = 156, width = 535, height = 734)

# --- Question count Label ---

questionCount = Label(
    qMenu, 
    text = "Question 1 of 10",
    font = ('Arial', 18, "bold"),
    bg = "#d9d9d9",
    fg = "#353535", 
)
questionCount.place(x = 31, y = 11, width = 470, height = 29)

# --- Score Display Area ---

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

# --- Questions Area for displaying Problems ---

questionBar = Label(
    qMenu, 
    text = f"{num1} {operation} {num2} = ?",
    font = ('Arial', 0, "bold"),
    bg = "#d9d9d9",
    fg = "#353535", 
)
questionBar.place(x = 32, y = 144, width = 472, height = 199)

# --- Area for User to enter their answers ---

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

# --- Feedback to User's answer ---

feedbackText = Label(
    qMenu, 
    text = "", 
    font = ('Arial', 18, "bold"),
    bg = "#2461AF",
    anchor = 'w',
)
feedbackText.place(x = 32, y = 481, width = 470, height = 29)

# --- Button for submitting User's answers ---

submitBtn = Button(
    qMenu,
    text = "Submit",
    font = ('Arial', 24, "bold"),
    fg = "#FFFFFF",
    bg = "#679EE6",
    border = 0,
    activebackground = "#8FB2E0",
    activeforeground = "#FFFFFF",
    command = lambda: submit()
)
submitBtn.place(x = 151, y = 524, width = 229, height = 66)

# ========= Results Page ========= 

rMenu = Frame(main, bg = "#2461AF")                         #Frame where the results are displayed
rMenu.place(x = 62, y = 156, width = 535, height = 734)

# --- Area to display overall feedback to User performance ---

message = Label(
    rMenu, 
    text = "", 
    font = ('Arial', 24, "bold"),
    bg = "#d9d9d9",
    fg = "#353535",
)
message.place(x = 44, y = 58, width = 452, height = 86)

# --- Creates another Frame for displaying the User's stats ---

statsArea = Frame(rMenu, bg = "#d9d9d9")
statsArea.place(x = 32, y = 184, width = 472, height = 376)

# --- User's stats ---

scoreTxt = Label(
    statsArea, 
    text = "Score:", 
    font = ('Arial', 24, "bold"), 
    bg = "#d9d9d9",
    fg = "#353535", 
    anchor = 'w', 
)
scoreTxt.place(x = 30, y = 30, width = 122, height = 44)
scoreTxtValue = Label(
    statsArea, 
    text = "", 
    font = ('Arial', 24, "bold"), 
    bg = "#d9d9d9",
    fg = "#353535",
    anchor = 'e'
)
scoreTxtValue.place(x = 311, y = 28, width = 116, height = 41)


lineBar = Frame(statsArea, bg = "#000000") 
lineBar.place(x = 30, y = 108, width = 410, height = 5)
lineBar1 = Frame(statsArea, bg = "#000000")
lineBar1.place(x = 30, y = 115, width = 410, height = 5)


answersTxt = Label(
    statsArea, 
    text = "Correct Answers:", 
    font = ('Arial', 24, "bold"), 
    bg = "#d9d9d9",
    fg = "#353535", 
    anchor = "w"
)
answersTxt.place(x = 30, y = 148, width = 329, height = 44)

firstTryTxt = Label(
    statsArea, 
    text = "First Try:", 
    font = ('Arial', 24), 
    bg = "#d9d9d9",
    fg = "#353535", 
    anchor = "w"
)
firstTryTxt.place(x = 30, y = 222, width = 212, height = 44)
firstTryValue = Label(
    statsArea, 
    text = "", 
    font = ('Arial', 24, "bold"), 
    bg = "#d9d9d9",
    fg = "#353535",
    anchor = "e"
)
firstTryValue.place(x = 311, y = 225, width = 116, height = 41)

secondTryTxt = Label(
    statsArea, 
    text = "Second Try:", 
    font = ('Arial', 24), 
    bg = "#d9d9d9",
    fg = "#353535", 
    anchor = "w"
)
secondTryTxt.place(x = 30, y = 279, width = 212, height = 44)
secondTryValue = Label(
    statsArea, 
    text = "", 
    font = ('Arial', 24, "bold"), 
    bg = "#d9d9d9",
    fg = "#353535",
    anchor = 'e'
)
secondTryValue.place(x = 311, y = 282, width = 116, height = 41)

# --- Gives the User an option to try the quiz again ---

tryAgainBtn = Button(
    rMenu,
    text = "Try Again",
    font = ('Arial', 24, "bold"),
    fg = "#FFFFFF",
    bg = "#679EE6",
    border = 0,
    activebackground = "#8FB2E0",
    activeforeground = "#FFFFFF",
    command = lambda: tryAgain()
)
tryAgainBtn.place(x = 151, y = 616, width = 229, height = 66)


currentFrame(menu)                                                  #puts the main menu at the very beginning
main.mainloop()