from tkinter import *

def add_1 (x):
    x = x + 1
    carre = canvas_main_window.create_rectangle(x, 100, x + 20, 120, fill="red")

x = 100
y = 100

fenetre = Tk()
fenetre.geometry(f"500x300")

canvas_main_window = Canvas(fenetre, bg="blue", width=500, height=300)
carre = canvas_main_window.create_rectangle(x, 100, x + 20, 120, fill="red")

fenetre.bind("<Right>", add_1(x))
# fenetre.bind("<Left>", x -= 1)
# fenetre.bind("<Up>", y += 1)
# fenetre.bind("<Down>", y -= 1)

canvas_main_window.pack()
fenetre.mainloop()
