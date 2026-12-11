import tkinter
import random

canvas = tkinter.Canvas(width=500, height=500, bg="blue")
canvas.pack()

farby = ["#FF0000","#CCCC00","#C0C0C0","#F05CFF","#FFCB44" ]
stop = 0

#vlocky
sneh = []
for i in range(100):
    x = random.randint(0, 500)
    y = random.randint(0, 500)

    sneh.append(canvas.create_oval(x, y, x+4, y+4, fill="white", outline=""))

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
hviezda_obj = canvas.create_text(250, 140, text="★", fill="gold", font="Arial 60")
#gule
gula1 = canvas.create_oval(230, 230, 250, 250, fill="#CCCC00", outline="")
gula2 = canvas.create_oval(270, 210, 290, 230, fill="#CCCC00", outline="")
gula3 = canvas.create_oval(250, 250, 270, 270, fill="#CCCC00", outline="")
gula4 = canvas.create_oval(250, 300, 270, 320, fill="#CCCC00", outline="")
gula5 = canvas.create_oval(220, 190, 240, 210, fill="#CCCC00", outline="")
gula6 = canvas.create_oval(215, 390, 235, 410, fill="#CCCC00", outline="")
gula7 = canvas.create_oval(300, 345, 320, 365, fill="#CCCC00", outline="")
gula8 = canvas.create_oval(200, 345, 220, 365, fill="#CCCC00", outline="")

def klik():
    plus()
    padanie()
    menenie()
    hviezda()
    striedanie()
    zhasinanie()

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
        canvas.itemconfig(gula1, fill=farby[a], state="normal")
        canvas.itemconfig(gula2, fill=farby[b], state="normal")
        canvas.itemconfig(gula3, fill=farby[e], state="normal")
        canvas.itemconfig(gula4, fill=farby[c], state="normal")
        canvas.itemconfig(gula5, fill=farby[a], state="normal")
        canvas.itemconfig(gula6, fill=farby[d], state="normal")
        canvas.itemconfig(gula7, fill=farby[a], state="normal")
        canvas.itemconfig(gula8, fill=farby[b], state="normal")
        canvas.after(300, menenie)

def hviezda():
    if stop % 2==1:
        canvas.itemconfig(hviezda_obj, font="Arial 70")
        canvas.update()
        canvas.after(200)
        canvas.itemconfig(hviezda_obj, font="Arial 80")
        canvas.update()
        canvas.after(200)
        canvas.itemconfig(hviezda_obj, font="Arial 90")
        canvas.update()
        canvas.after(200)
        canvas.itemconfig(hviezda_obj, font="Arial 80")
        canvas.update()
        canvas.after(200)
        canvas.itemconfig(hviezda_obj, font="Arial 70")
        canvas.update()
        canvas.after(200)
        canvas.itemconfig(hviezda_obj, font="Arial 60")
        canvas.update()
        canvas.after(200, hviezda)

den = 0

def striedanie():
    if stop % 2==1:
        global den
        den = den + 1
        if den % 2==1:
            canvas.config(bg="blue")
        else:
            canvas.config(bg="#000080")
        canvas.after(3000, striedanie)

def zhasinanie():
    if stop % 2==1:
        canvas.update()
        canvas.after(500)
        canvas.itemconfig(gula1, state="hidden")
        canvas.update()
        canvas.after(100)
        canvas.itemconfig(gula2, state="hidden")
        canvas.update()
        canvas.after(100)
        canvas.itemconfig(gula3, state="hidden")
        canvas.update()
        canvas.after(100)
        canvas.itemconfig(gula4, state="hidden")
        canvas.update()
        canvas.after(100)
        canvas.itemconfig(gula5, state="hidden")
        canvas.update()
        canvas.after(100)
        canvas.itemconfig(gula6, state="hidden")
        canvas.update()
        canvas.after(100)
        canvas.itemconfig(gula7, state="hidden")
        canvas.update()
        canvas.after(100)
        canvas.itemconfig(gula8, state="hidden")
        canvas.update()
        canvas.after(500,zhasinanie)

def padanie():
    if stop % 2==1:
        for v in sneh:
            canvas.move(v, 0, 5)
            if canvas.coords(v)[1] > 500:
                canvas.move(v, 0, -500)
        canvas.after(50, padanie)
    

tlacidlo = tkinter.Button(canvas, text="Rozsvietit", width=15, height=2, command=klik,)
tlacidlo.place(x=30, y=435)

tkinter.mainloop()