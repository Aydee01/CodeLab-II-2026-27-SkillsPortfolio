import os
import random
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

jokes = []
speech = ""
current = ""

with open(os.path.join(base, "randomJokes.txt")) as file:
    for item in file:
        item = item.strip()
        if "?" in item:
            setup, _, punch = item.partition("?")
            jokes.append((setup + "?", punch.strip()))

def tellJoke():
    global current
    current = random.choice(jokes)
    aJoke.config(text = f"> {current[0]}", anchor = 'w', wrap = 241)

    speech = "Tell me a Joke!"
    gChoice.config(text = f"> {speech}")

def tellPunch():
    global speech
    if current:
        aJoke.config(text = f"> {current[1]}")
    else:
        aJoke.config(text = "Ask me for a Joke First!")

def anotherJoke():
    tellJoke()

    speech = "Tell me another Joke!"
    gChoice.config(text = f"> {speech}")

bckgrd = Frame(main, bg = "#FFFFFF")
bckgrd.place(x = 0, y = 0, width = 457, height = 411)

Gengar = Label(bckgrd, image = img, border = 0)
Gengar.place(x = 41, y = 80)
gName = Label(
    bckgrd,
    text = 'Gengar',
    font = ('Terminal', 20),
    bg = "#ffffff",
    border = 0,
    anchor = 'w',
)
gName.place(x = 240, y = 188, width = 121, height = 41)

gChoice = Label(
    bckgrd,
    text = f'> "{speech}"',                     #
    font = ('Terminal', 8),
    bg = "#ffffff",
    border = 0,
    anchor = 'w',
)
gChoice.place(x = 240, y = 220, width = 195, height = 24)

Alexa = Label(bckgrd, image = img1, border = 0)
Alexa.place(x = 291, y = 59)

aJoke = Label(
    bckgrd,
    text = f'> ',                     #
    font = ('Terminal', 10),
    bg = "#ffffff",
    border = 0,
    
)
aJoke.place(x = 26, y = 52, width = 241, height = 90)

aName = Label(
    bckgrd,
    text = 'Alexa',
    font = ('Terminal', 20),
    bg = "#ffffff",
    border = 0,
    anchor = 'w',
)
aName.place(x = 20, y = 41, width = 121, height = 41)

Status = Label(bckgrd, image = img3, border = 0)
Status.place(x = 0, y = 276)

msg = Label(
    bckgrd,
    text = "What Will\nYou Do?",
    font = ('Terminal', 20, 'bold'),
    bg = "#FFFFFF",
)
msg.place(x = 20, y = 311, width = 161, height = 71)

Actions = Label(bckgrd, image = img2, border = 0)
Actions.place(x = 185, y = 276)

joke = Button(
    bckgrd,
    text = '"Tell me a Joke!"',
    font = ('Terminal', 8),
    bg = "#ffffff",
    border = 0,
    anchor = 'w',
    command = lambda: tellJoke()
)
joke.place(x = 209, y = 319, width = 110, height = 16)

punchline = Button(
    bckgrd,
    text = "Show Punchline",
    font = ('Terminal', 8),
    bg = "#ffffff",
    border = 0,
    anchor = 'e',
    command = lambda: tellPunch()
)
punchline.place(x = 338, y = 319, width = 96, height = 16)

nextJoke = Button(
    bckgrd,
    text = '"Tell me Another One!"',
    font = ('Terminal', 8),
    bg = "#ffffff",
    border = 0,
    anchor = 'w',
    command = lambda: anotherJoke()
)
nextJoke.place(x = 209, y = 355, width = 141, height = 16)

Quit = Button(
    bckgrd,
    text = "Quit",
    font = ('Terminal', 8),
    bg = "#ffffff",
    border = 0,
    anchor = 'e',
    command = lambda: main.destroy()
)
Quit.place(x = 406, y = 355, width = 28, height = 16)
main.mainloop() 