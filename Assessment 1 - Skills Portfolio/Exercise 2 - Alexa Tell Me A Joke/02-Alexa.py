import os
from tkinter import *
from PIL import ImageTk, Image

main = Tk()

main.geometry("457x411")
main.title("Alexa Tell Me a Joke")

base = os.path.dirname(os.path.abspath(__file__))
img = ImageTk.PhotoImage(Image.open(os.path.join(base, "Frame 19.png")))
img1 = ImageTk.PhotoImage(Image.open(os.path.join(base, "Alexa.png")))
img2 = ImageTk.PhotoImage(Image.open(os.path.join(base, "ActionsBar.png")))
img3 = ImageTk.PhotoImage(Image.open(os.path.join(base, "StatusBar.png")))

bckgrd = Frame(main, bg = "#FFFFFF")
bckgrd.place(x = 0, y = 0, width = 457, height = 411)

Gengar = Label(bckgrd, image = img, border = 0)
Gengar.place(x = 41, y = 80)

Alexa = Label(bckgrd, image = img1, border = 0)
Alexa.place(x = 291, y = 59)

Status = Label(bckgrd, image = img3, border = 0)
Status.place(x = 0, y = 276)

Actions = Label(bckgrd, image = img2, border = 0)
Actions.place(x = 185, y = 274)



Label(main, text="Alexa, tell me a joke", font=("Terminal", 12)).pack()
main.mainloop()