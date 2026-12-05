from tkinter import*
window = Tk()
window.title("School Routine")
window.geometry("180x100")
print("1. Finish ClassWork/HomeWork\n2. Finish Extension\n3. FreeTime!")
def handle_keypress(event):
    """Print the school task number pressed"""
    print("Task done:", event.char)
window.bind("<Key>",handle_keypress)
def handle_click(event):
    print("\nWell Done Now please Finish ClassWork/HomeWork\nFinish The Extension Task\nWell Done Now You Can Have FreeTime!")
button = Button(text="Check Routine")
button.pack()
button.bind("<Button-1>", handle_click)
window.mainloop()


