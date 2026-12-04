from tkinter import*
from tkinter import messagebox
root = Tk()
root.geometry("200x200")
def msg():
    messagebox.showwarning("Alert", "Stop! Virus Found.", parent = root)
    result = messagebox.askyesno("Confirmation","Do You Want To Keep Scanning?",parent = root)
    if result:
        messagebox.showinfo("Scanning","Scanning Started.")
    else:
        messagebox.showinfo("Cancel","Scanning Cancelled.")
button = Button(root,text ="Scan For Virus",command=msg)
button.place(x= 40,y = 80)
root.mainloop()