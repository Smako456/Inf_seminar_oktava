import tkinter
import random

canvas = tkinter.Canvas(width=500, height=500, bg="blue")
canvas.pack()

farby = ["#FF0000","#CCCC00","#C0C0C0","#F05CFF","#FFCB44" ]
stop = 0

#vlocky
for i in range(100):
    x = random.randint(0, 500)
    y = random.randint(0, 500)

    canvas.create_oval(x, y, x+4, y+4, fill="white", outline="")

#sneh
canvas.create_rectangle(0, 400, 500, 500, fill="white")

#kmen
canvas.create_rectangle(225, 420, 275, 470, fill="brown")

#prva vetva
canvas.create_polygon(100, 420, 220, 300, 280, 300, 400, 420, fill="green")
#druha vetva
canvas.create_polygon(150, 320, 220, 250, 280, 250, 350, 320, fill="green")
#tretia vetva
canvas.create_polygon(175, 250, 250, 150, 325, 250, fill="green")

#hviezda
canvas.create_text(250, 140, text="★", fill="gold", font="Arial 60")
#gule
canvas.create_oval(230, 230, 250, 250, fill="#CCCC00", outline="")
canvas.create_oval(270, 210, 290, 230, fill="#CCCC00", outline="")
canvas.create_oval(250, 250, 270, 270, fill="#CCCC00", outline="")
canvas.create_oval(250, 300, 270, 320, fill="#CCCC00", outline="")
canvas.create_oval(220, 190, 240, 210, fill="#CCCC00", outline="")
canvas.create_oval(215, 390, 235, 410, fill="#CCCC00", outline="")
canvas.create_oval(300, 345, 320, 365, fill="#CCCC00", outline="")
canvas.create_oval(200, 345, 220, 365, fill="#CCCC00", outline="")

def klik():
    plus()
    menenie()

def plus():
    global stop
    stop = stop + 1

def menenie():
    if stop % 2==1:
        a = random.randint(0,4)
        b = random.randint(0,4)
        c = random.randint(0,4)
        d = random.randint(0,4)
        e = random.randint(0,4)
        canvas.create_oval(230, 230, 250, 250, fill=farby[a], outline="")
        canvas.create_oval(270, 210, 290, 230, fill=farby[b], outline="")
        canvas.create_oval(250, 250, 270, 270, fill=farby[e], outline="")
        canvas.create_oval(250, 300, 270, 320, fill=farby[c], outline="")
        canvas.create_oval(220, 190, 240, 210, fill=farby[a], outline="")
        canvas.create_oval(215, 390, 235, 410, fill=farby[d], outline="")
        canvas.create_oval(300, 345, 320, 365, fill=farby[a], outline="")
        canvas.create_oval(200, 345, 220, 365, fill=farby[b], outline="")
        canvas.after(300, menenie)

tlacidlo = tkinter.Button(canvas, text="Farby", width=15, height=2, command=klik,)
tlacidlo.place(x=30, y=435)

tkinter.mainloop()