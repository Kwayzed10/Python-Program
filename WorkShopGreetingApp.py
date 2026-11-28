from tkinter import*
from datetime import date
root=Tk()
root.title("Workshop Participant Greeting")
root.geometry('500x400')
lbl=Label(text="Welcome To The Workshop!",fg="white",bg="#072F5F",height=2,width=300)
instructions=Label(text="Please enter your full name below to check in.",
fg="#072F5F")
name_lbl=Label(text="Participant Name",bg="#3895D3",
fg="white")
name_entry=Entry()
def display():
    name=name_entry.get()
    greet="Hello "+name+"!\n"
    message="Welcome to the Workshop.\nWe are happy to have you here!\nToday's Date Is: "
    text_box.delete("1.0",END)
    text_box.insert(END,greet)
    text_box.insert(END,message)
    text_box.insert(END,date.today())
text_box=Text(height=6,width=40)
btn=Button(text="Check In",command=display,height=1,
bg="#1261A0",fg="white")
lbl.pack()
instructions.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pack()
root.mainloop()