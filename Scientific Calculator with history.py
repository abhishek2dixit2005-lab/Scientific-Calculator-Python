# ------------------------------------------------------------
# Project Name : Scientific Calculator with History
# Submitted By  : Abhishek Dixit (MCA)
# Description   : A GUI based scientific calculator using Tkinter
#                 that can perform basic and advanced calculations
#                 and also saves calculation history.
# ------------------------------------------------------------

from tkinter import *
import math

# main window
root = Tk()
root.title("Scientific Calculator")
root.geometry("520x650")
root.config(bg="#1f1f1f")
root.resizable(False, False)

# expression and history list
exp = ""
text_input = StringVar()
history_list = []  # store all calculations

# ---------------- Functions ----------------
def press(num):
    """Add number/operator to expression"""
    global exp
    exp = exp + str(num)
    text_input.set(exp)

def clear():
    """Clear display"""
    global exp
    exp = ""
    text_input.set("")

def back():
    """Delete last character"""
    global exp
    exp = exp[:-1]
    text_input.set(exp)

def equal():
    """Evaluate the expression"""
    global exp, history_list
    try:
        result = str(eval(exp))
        text_input.set(result)
        # save history
        history_list.append(f"{exp} = {result}")
        exp = result
    except:
        text_input.set("Error")
        exp = ""

def sci(op):
    """Scientific operations"""
    global exp, history_list
    try:
        val = float(eval(exp))
        if op == "sqrt":
            res = math.sqrt(val)
        elif op == "sin":
            res = math.sin(math.radians(val))
        elif op == "cos":
            res = math.cos(math.radians(val))
        elif op == "tan":
            res = math.tan(math.radians(val))
        elif op == "log":
            res = math.log10(val)
        elif op == "ln":
            res = math.log(val)
        elif op == "x2":
            res = val ** 2
        elif op == "x3":
            res = val ** 3
        elif op == "pi":
            res = math.pi
        elif op == "e":
            res = math.e
        else:
            res = "Error"
        text_input.set(str(res))
        history_list.append(f"{op}({val}) = {res}")
        exp = str(res)
    except:
        text_input.set("Error")
        exp = ""

# ---------- Keyboard Input ----------
def key_event(e):
    key = e.char
    if key in "0123456789.+-*/()":
        press(key)
    elif key == "\r":   # Enter key
        equal()
    elif key == "\x08": # Backspace
        back()

root.bind("<Key>", key_event)

# ---------- History Window ----------
def show_history():
    """Open new window to display history"""
    if not history_list:
        messagebox.showinfo("History", "No calculations yet!")
        return

    win = Toplevel(root)
    win.title("Calculation History")
    win.geometry("400x400")
    win.config(bg="#2c2c2c")

    Label(win, text="Calculation History", font=("Arial", 16, "bold"),
          fg="white", bg="#2c2c2c").pack(pady=10)

    history_box = Text(win, font=("Arial", 12), bg="#1e1e1e", fg="white", wrap=WORD)
    history_box.pack(expand=True, fill=BOTH, padx=10, pady=10)

    for item in history_list[-100:]:  # show last 100
        history_box.insert(END, item + "\n")

    def clear_history():
        history_list.clear()
        history_box.delete(1.0, END)

    Button(win, text="Clear History", font=("Arial", 12, "bold"), bg="#d35400",
           fg="white", command=clear_history).pack(pady=8)

# ---------- Entry Box ----------
entry = Entry(root, textvariable=text_input, font=("Arial", 22, "bold"),
              bg="#333", fg="white", bd=8, relief=RIDGE, justify="right")
entry.grid(row=0, column=0, columnspan=5, pady=10, ipady=10)

# ---------- Button Style ----------
btn_color = "#2d2d2d"
btn_font = ("Arial", 16, "bold")

def btn(txt, r, c, cmd=None, color=btn_color):
    Button(root, text=txt, width=5, height=2, font=btn_font, fg="white",
           bg=color, bd=4, relief=RAISED, command=cmd).grid(row=r, column=c, padx=3, pady=3)

# ---------- Buttons ----------
# Row 1
btn("C", 1, 0, clear, "#d35400")
btn("←", 1, 1, back, "#d35400")
btn("(", 1, 2, lambda: press("("))
btn(")", 1, 3, lambda: press(")"))
btn("/", 1, 4, lambda: press("/"), "#27ae60")

# Row 2
btn("7", 2, 0, lambda: press(7))
btn("8", 2, 1, lambda: press(8))
btn("9", 2, 2, lambda: press(9))
btn("*", 2, 3, lambda: press("*"), "#27ae60")
btn("x²", 2, 4, lambda: sci("x2"), "#8e44ad")

# Row 3
btn("4", 3, 0, lambda: press(4))
btn("5", 3, 1, lambda: press(5))
btn("6", 3, 2, lambda: press(6))
btn("-", 3, 3, lambda: press("-"), "#27ae60")
btn("√", 3, 4, lambda: sci("sqrt"), "#8e44ad")

# Row 4
btn("1", 4, 0, lambda: press(1))
btn("2", 4, 1, lambda: press(2))
btn("3", 4, 2, lambda: press(3))
btn("+", 4, 3, lambda: press("+"), "#27ae60")
btn("x³", 4, 4, lambda: sci("x3"), "#8e44ad")

# Row 5
btn("0", 5, 0, lambda: press(0))
btn(".", 5, 1, lambda: press("."))
btn("=", 5, 2, equal, "#2980b9")
btn("%", 5, 3, lambda: press("/100*"))
btn("log", 5, 4, lambda: sci("log"), "#8e44ad")

# Row 6
btn("sin", 6, 0, lambda: sci("sin"), "#8e44ad")
btn("cos", 6, 1, lambda: sci("cos"), "#8e44ad")
btn("tan", 6, 2, lambda: sci("tan"), "#8e44ad")
btn("ln", 6, 3, lambda: sci("ln"), "#8e44ad")
btn("π", 6, 4, lambda: sci("pi"), "#8e44ad")

# Row 7
btn("e", 7, 0, lambda: sci("e"), "#8e44ad")
btn("History", 7, 1, show_history, "#16a085")

# ---------- Main Loop ----------
root.mainloop()
