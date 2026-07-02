import tkinter as tk

root = tk.Tk()
root.title("Calculator")
root.geometry("350x450")
root.configure(bg="#f2f2f2")

expression = ""


def press(num):
    global expression
    expression += str(num)
    equation.set(expression)


def clear():
    global expression
    expression = ""
    equation.set("")
    give_me_btn.config(text="Give Me Ans")


def equalpress():
    global expression
    try:
        total = str(eval(expression))
        expression = total          # Store the answer for future calculations
        equation.set(total)
        give_me_btn.config(text="Ans: " + total)
    except:
        equation.set("Error")
        give_me_btn.config(text="Give Me Ans")
        expression = ""


equation = tk.StringVar()

entry = tk.Entry(
    root,
    textvariable=equation,
    font=("Arial", 20),
    bd=10,
    relief="sunken",
    justify="right"
)
entry.grid(row=0, column=0, columnspan=4, ipadx=8, ipady=20, pady=10)


buttons = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("+", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("-", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("*", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("C", 4, 2), ("/", 4, 3),
]

for (text, row, col) in buttons:
    action = lambda x=text: press(x) if x != "C" else clear()

    tk.Button(
        root,
        text=text,
        padx=20,
        pady=20,
        font=("Arial", 16),
        command=action
    ).grid(row=row, column=col, sticky="nsew", padx=3, pady=3)


give_me_btn = tk.Button(
    root,
    text="Give Me Ans",
    font=("Arial", 16, "bold"),
    bg="green",
    fg="white",
    command=equalpress
)
give_me_btn.grid(
    row=5,
    column=0,
    columnspan=4,
    sticky="nsew",
    padx=5,
    pady=10,
    ipadx=5,
    ipady=10
)


for i in range(6):
    root.grid_rowconfigure(i, weight=1)

for j in range(4):
    root.grid_columnconfigure(j, weight=1)


root.mainloop()