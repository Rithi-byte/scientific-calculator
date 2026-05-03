import tkinter as tk
import math

# Create window
root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("350x500")
root.configure(bg="#1e293b")

# Entry box
entry = tk.Entry(root, font=("Arial", 20), bd=5, relief=tk.RIDGE, justify="right")
entry.pack(fill=tk.BOTH, ipadx=8, ipady=15, padx=10, pady=10)

# Function to insert value
def click(value):
    entry.insert(tk.END, value)

# Clear
def clear():
    entry.delete(0, tk.END)

# Evaluate
def calculate():
    try:
        expr = entry.get()
        result = eval(expr)
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

# Scientific functions
def sin_func():
    try:
        val = float(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(math.sin(math.radians(val))))
    except:
        entry.insert(tk.END, "Error")

def cos_func():
    try:
        val = float(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(math.cos(math.radians(val))))
    except:
        entry.insert(tk.END, "Error")

def tan_func():
    try:
        val = float(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(math.tan(math.radians(val))))
    except:
        entry.insert(tk.END, "Error")

def log_func():
    try:
        val = float(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(math.log10(val)))
    except:
        entry.insert(tk.END, "Error")

def sqrt_func():
    try:
        val = float(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(math.sqrt(val)))
    except:
        entry.insert(tk.END, "Error")

def power_func():
    try:
        val = float(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(val ** 2))
    except:
        entry.insert(tk.END, "Error")

# Button frame
frame = tk.Frame(root, bg="#1e293b")
frame.pack()

# Button style
btn_style = {
    "font": ("Arial", 12),
    "width": 5,
    "height": 2,
    "bg": "#334155",
    "fg": "white"
}

# Buttons layout
buttons = [
    ("7", lambda: click("7")), ("8", lambda: click("8")), ("9", lambda: click("9")), ("/", lambda: click("/")),
    ("4", lambda: click("4")), ("5", lambda: click("5")), ("6", lambda: click("6")), ("*", lambda: click("*")),
    ("1", lambda: click("1")), ("2", lambda: click("2")), ("3", lambda: click("3")), ("-", lambda: click("-")),
    ("0", lambda: click("0")), (".", lambda: click(".")), ("=", calculate), ("+", lambda: click("+")),
]

row = 0
col = 0

for (text, func) in buttons:
    tk.Button(frame, text=text, command=func, **btn_style).grid(row=row, column=col, padx=5, pady=5)
    col += 1
    if col > 3:
        col = 0
        row += 1

# Scientific buttons
sci_buttons = [
    ("sin", sin_func), ("cos", cos_func), ("tan", tan_func),
    ("log", log_func), ("√", sqrt_func), ("x²", power_func),
    ("C", clear)
]

for i, (text, func) in enumerate(sci_buttons):
    tk.Button(frame, text=text, command=func, bg="#0ea5e9", fg="black",
              font=("Arial", 11), width=5, height=2).grid(row=row + i//4 + 1, column=i % 4, padx=5, pady=5)

root.mainloop()