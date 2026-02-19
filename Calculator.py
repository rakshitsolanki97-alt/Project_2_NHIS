import tkinter as tk
import math

root = tk.Tk()
root.title("Calculator")
root.geometry("360x520")
root.resizable(False, False)

BG = "#1a1a1a"
SCREEN_BG = "#111111"
BTN_BG = "#2b2b2b"
OP_BG = "#3a3a3a"
EQ_BG = "#4a4a4a"
CLEAR_BG = "#d32f2f"
BORDER = "#555555"
TEXT = "white"

root.configure(bg=BORDER)

expr = ""
result_text = "0"

outer_border = tk.Frame(root, bg=BG)
outer_border.pack(fill="both", expand=True, padx=2, pady=2)

tk.Label(outer_border, text="Standard",
         font=("Times New Roman", 14, "bold"),
         bg=BG, fg=TEXT).pack(anchor="w", padx=14, pady=(12, 6))

screen_outer = tk.Frame(outer_border, bg=BG)
screen_outer.pack(fill="x", padx=14, pady=(0, 10))

screen = tk.Frame(screen_outer, bg=SCREEN_BG,
                  highlightbackground=BORDER,
                  highlightthickness=2)
screen.pack(fill="x", ipady=10)

eq_label = tk.Label(screen, text="",
                    font=("Times New Roman", 11, "bold"),
                    bg=SCREEN_BG, fg="#bbbbbb",
                    anchor="e")
eq_label.pack(fill="x", padx=10, pady=(4, 0))

res_label = tk.Label(screen, text="0",
                     font=("Times New Roman", 30, "bold"),
                     bg=SCREEN_BG, fg=TEXT,
                     anchor="e")
res_label.pack(fill="x", padx=10, pady=(0, 4))

def format_ans(val):
    try:
        if float(val).is_integer():
            return str(int(float(val)))
        else:
            return str(round(float(val), 12)).rstrip("0").rstrip(".")
    except:
        return str(val)


def fit_text(s, max_len=18):
    if len(s) <= max_len:
        return s
    try:
        return "{:.6e}".format(float(s))
    except:
        return s[-max_len:]

def show():
    eq_label.config(text=fit_text(expr, 28))
    res_label.config(text=fit_text(result_text, 18))

def last_number():
    num = ""
    for ch in expr[::-1]:
        if ch in "+-*/":
            break
        num = ch + num
    return num

def press(x):
    global expr, result_text
    expr += str(x)
    ln = last_number()
    result_text = ln if ln else "0"
    show()

def clear():
    global expr, result_text
    expr = ""
    result_text = "0"
    show()

def back():
    global expr, result_text
    expr = expr[:-1]
    ln = last_number()
    result_text = ln if ln else "0"
    show()

def equal():
    global expr, result_text
    try:
        ans = eval(expr)
        ans = format_ans(ans)
        eq_label.config(text=fit_text(expr + " =", 28))
        expr = ans
        result_text = ans
        show()
    except:
        result_text = "Error"
        expr = ""
        show()

def sqr():
    global expr, result_text
    try:
        if expr != "":
            ans = float(eval(expr)) ** 2
            ans = format_ans(ans)
            eq_label.config(text=fit_text(f"({expr})²", 28))
            expr = ans
            result_text = ans
            show()
    except:
        result_text = "Error"
        expr = ""
        show()

def sqr_root():
    global expr, result_text
    try:
        if expr != "":
            ans = math.sqrt(float(eval(expr)))
            ans = format_ans(ans)
            eq_label.config(text=fit_text(f"√({expr})", 28))
            expr = ans
            result_text = ans
            show()
    except:
        result_text = "Error"
        expr = ""
        show()

def percent():
    global expr, result_text
    try:
        if expr != "":
            ans = float(eval(expr)) / 100
            ans = format_ans(ans)
            eq_label.config(text=fit_text(f"({expr})%", 28))
            expr = ans
            result_text = ans
            show()
    except:
        result_text = "Error"
        expr = ""
        show()

frame = tk.Frame(outer_border, bg=BG)
frame.pack(expand=True, fill="both", padx=12, pady=8)


def make_btn(text, row, col, command, bg=BTN_BG, fg=TEXT):
    b = tk.Button(frame, text=text, command=command,
                  font=("Times New Roman", 17, "bold"),
                  bg=bg, fg=fg,
                  bd=2, relief="raised",
                  activebackground="#444444",
                  width=5, height=2)
    b.grid(row=row, column=col, padx=4, pady=4, sticky="nsew")

make_btn("⌫", 0, 0, back, bg=OP_BG)
make_btn("√", 0, 1, sqr_root, bg=OP_BG)
make_btn("x²", 0, 2, sqr, bg=OP_BG)
make_btn("C", 0, 3, clear, bg=CLEAR_BG, fg="white")

make_btn("7", 1, 0, lambda: press("7"))
make_btn("8", 1, 1, lambda: press("8"))
make_btn("9", 1, 2, lambda: press("9"))
make_btn("÷", 1, 3, lambda: press("/"), bg=OP_BG)

make_btn("4", 2, 0, lambda: press("4"))
make_btn("5", 2, 1, lambda: press("5"))
make_btn("6", 2, 2, lambda: press("6"))
make_btn("×", 2, 3, lambda: press("*"), bg=OP_BG)

make_btn("1", 3, 0, lambda: press("1"))
make_btn("2", 3, 1, lambda: press("2"))
make_btn("3", 3, 2, lambda: press("3"))
make_btn("−", 3, 3, lambda: press("-"), bg=OP_BG)

make_btn(".", 4, 0, lambda: press("."))
make_btn("0", 4, 1, lambda: press("0"))
make_btn("%", 4, 2, percent, bg=OP_BG)
make_btn("+", 4, 3, lambda: press("+"), bg=OP_BG)

make_btn("=", 5, 0, equal, bg=EQ_BG)
frame.grid_slaves(row=5, column=0)[0].grid(columnspan=4, sticky="nsew")

for i in range(6):
    frame.grid_rowconfigure(i, weight=1)
for j in range(4):
    frame.grid_columnconfigure(j, weight=1)

show()
root.mainloop()