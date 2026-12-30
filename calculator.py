import tkinter as tk

# Create the main window
root = tk.Tk()
root.title("Python Calculator")
root.geometry("350x500")
root.config(bg="black")

# Create the calculator display
display = tk.Entry(root, font=("Arial", 24),
                   justify="right", bg="white")
display.pack(fill="both", padx=10, pady=10)

# Function to display numbers
def click(value):
    display.insert(tk.END, value)

# Function to clear the display
def clear():
    display.delete(0, tk.END)

# Function to calculate the answer
def calculate():
    try:
        answer = eval(display.get())
        clear()
        display.insert(tk.END, str(answer))
    except:
        clear()
        display.insert(tk.END, "Error")

# Create buttons
buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", ".", "=", "+"
]

frame = tk.Frame(root, bg="black")
frame.pack(expand=True, fill="both")

# Arrange buttons in rows and columns
row = 0
column = 0

for button in buttons:
    if button == "=":
        action = calculate
    else:
        action = lambda b=button: click(b)

    tk.Button(
        frame,
        text=button,
        font=("Arial", 20),
        bg="orange",
        command=action
    ).grid(row=row, column=column,
           sticky="nsew", padx=3, pady=3)

    column += 1

    if column == 4:
        column = 0
        row += 1

# Make buttons expand
for i in range(4):
    frame.columnconfigure(i, weight=1)
    frame.rowconfigure(i, weight=1)

# Create clear button
tk.Button(root, text="C", font=("Arial", 20),
          bg="red", fg="white",
          command=clear).pack(fill="x")

# Run the calculator
root.mainloop()