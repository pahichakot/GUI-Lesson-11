#Student Registration
from tkinter import *
from tkinter.ttk import *

#Setup
root = Tk()
root.title("Student Registration")
root.geometry("500x500")

#Title - Label
title = Label(root, text = "Coding Class Registration", font = ("Helvetica", 16, "bold"))
title.pack(pady = 10)

#Course Selection - Label
course_selection = Label(root, text = "Select your course: ", font = ("Helvetica", 14, "normal"))
course_selection.pack(pady = 20)

#Options - Combobox
courses = StringVar()
options = Combobox(root, textvariable = courses, width = 20)

#Articulate possible values
options["values"] = ("Python", "Game Development", "Web Design")
options.pack(pady = 10)

#Timings - Label
timings = Label(root, text = "Select batch timings: ", font = ("Helvetica", 14, "normal"))
timings.pack(pady = 10)

#Morning or Evening - Radiobuttons
times = StringVar()

am = Radiobutton(root, text = "Morning Batch", variable = times, value = "Morning Batch")
am.pack(pady = 10)

pm = Radiobutton(root, text = "Evening Batch", variable = times, value = "Evening Batch")
pm.pack(pady = 10)

#Logic - Function
def logic():
    course = courses.get()
    time = times.get()
    
    #Result - Label
    result = Label(root, text = "Registered for " + course + " in the " + time, foreground = "green", font = ("Helvetica", 12, "bold"))
    result.pack(pady = 10)

    #result.config(text = "Registered for " + course + " in the " + time, fg = "green")

#Enroll Now - Button
enroll = Button(root, text = "Enroll Now", command = logic)
enroll.pack(pady = 20)

root.mainloop()