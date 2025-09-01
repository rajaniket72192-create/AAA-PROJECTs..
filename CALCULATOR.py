


import tkinter as tk

root = tk.Tk()
root.title("Bottom Calc")
root.geometry("240x360")  # window height

equation = ""
display = tk.StringVar()

# Top banner (green text, no background change)
banner = tk.Label(root, text="MAST CALCULATOR", fg="green",
                  font=("Arial", 16, "bold"), pady=10)
banner.pack(side="top", fill="x")

# Frame for calculator at the bottom
frame = tk.Frame(root)
frame.pack(side="bottom", fill="x")

# Entry box
entry = tk.Entry(frame, textvariable=display, font=("Arial", 14),
                 bd=2, relief="sunken", justify="right")
entry.grid(row=0, column=0, columnspan=4, ipadx=3, ipady=5, padx=5, pady=5, sticky="we")

def press(num):
    global equation
    equation += str(num)
    display.set(equation)

def clear():
    global equation
    equation = ""
    display.set("")

def equal():
    global equation
    try:
        result = str(eval(equation))
        display.set(result)
        equation = result
    except:
        display.set("Error")
        equation = ""

buttons = [
    ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
    ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
    ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
    ('0',4,0), ('.',4,1), ('+',4,2), ('=',4,3)
]

for (text, row, col) in buttons:
    if text == "=":
        b = tk.Button(frame, text=text, width=4, height=2, bg="#4CAF50", fg="white",
                      font=("Arial", 12), command=equal)
    else:
        b = tk.Button(frame, text=text, width=4, height=2,
                      font=("Arial", 12), command=lambda t=text: press(t))
    b.grid(row=row, column=col, padx=2, pady=2)

clear_btn = tk.Button(frame, text="C", width=18, height=2, bg="#f44336", fg="white",
                      font=("Arial", 12), command=clear)
clear_btn.grid(row=5, column=0, columnspan=4, padx=5, pady=5)
root.mainloop()