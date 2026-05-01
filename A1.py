# Import necessary libraries
from tkinter import *

# Setting up Main Window
root = Tk()
root.geometry("400x300")
root.title("main")

# Function to open New (Top Level) Window
def topwin():
    # Setting up Top window
    top = Toplevel()
    top.geometry("190x100")
    top.title("toplevel")

    # Adding a label widget to Top window
    l2 = Label(top, text="This is toplevel window")
    l2.pack()

    top.mainloop()

# Adding a label and button widget to Root (Main) Window
l = Label(root, text="This is root window")
btn = Button(root, text="click here to open another window", command=topwin)

# Arranging widget
l.pack()
btn.pack()

root.mainloop()