import tkinter as tk
from tkinter import messagebox
root = tk.Tk()
root.title("My Mini Restuarant")
root.geometry("400x500")
root.config(bg = "lightblue")
burger_price = 13
pizza_price = 50
fries_price = 3.75
juice_price = 12
title = tk.Label(root,text = "Welcome To My Resturaunt/Cafe",font = ("Arial",18,"bold"), bg = "orange")
title.pack(pady = 15)
tk.Label(root,text = "Select Your Food and Enter Your Quantity",bg = "lightyellow",font = ("Arial",11)).pack()
tk.Label(root,text = "Burger (QAR.  15)",bg = "lightyellow").pack()
burger = tk.Entry(root)
burger.pack(pady = 5)
tk.Label(root,text = "Pizza (QAR.  50)",bg = "lightyellow").pack()
pizza = tk.Entry(root)
pizza.pack(pady = 5)
tk.Label(root,text = "Fries (QAR. 3.75)",bg = "lightyellow").pack()
fries = tk.Entry(root)
fries.pack(pady = 5)
tk.Label(root,text = "Juice (QAR.  12)",bg = "lightyellow").pack()
juice = tk.Entry(root)
juice.pack(pady = 5)
def calculate_bill():
    b = int(burger.get() or 0)
    p = int(pizza.get() or 0)
    f = int(fries.get() or 0)
    j = int(juice.get() or 0)
    total = (b * burger_price) + \
            (p * pizza_price) + \
            (f * fries_price) + \
            (j * juice_price)
    messagebox.showinfo("Your Bill","Your Total Is QAR. " + str(total))
tk.Button(root,text = "Calculate Bill",command = calculate_bill,bg = "green",fg = "white",font = ("Arial",12,"bold")).pack(pady = 20)
tk.Button(root,text = "Exit",command = root.destroy,bg = "red",fg = "white").pack()
root.mainloop()
