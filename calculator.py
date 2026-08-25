from tkinter import *

calculator = Tk()

calculator.update()


calculator.title("Calculator")
calculator.iconbitmap("calculator.ico")
calculator.geometry("320x495")
calculator.configure(background="#181818")

# Make 9 rows expand
for i in range(9):
    calculator.grid_rowconfigure(i, weight=1)

# Make 4 columns expand
for i in range(4):
    calculator.grid_columnconfigure(i, weight=1)

display = Entry(calculator, fg="white", bg="#181818", font=("Arial", 24))
display.grid(row=0, column=0,rowspan=4, columnspan=4, sticky="nsew")



first_number = None
operator=None
second_number = None
last_was_equals = False


def button_clicked(value):
    global last_was_equals

    if last_was_equals:
        display.delete(0, "end")
        last_was_equals = False

    display.insert("end", value)

def format_result(result):
    if isinstance(result, float) and result.is_integer():
        return str(int(result))

    return str(result)

def backspace():
    current= display.get()
    display.delete(0, "end")
    display.insert("end", current[:-1])

def decimal_click():
    current = display.get()

    if "." in current:
        return

    if current == "":
        display.insert("end", "0")

    display.insert("end", ".")

def clear_display():
    global first_number
    global operator
    global second_number
    global last_was_equals

    display.delete(0, "end")
    first_number = None
    operator = None
    second_number = None
    last_was_equals = False

def percentage():
    current = float(display.get())
    result = current / 100

    display.delete(0, "end")
    display.insert("end", result)

def calculate(first, second, operator):
    if operator == "+":
        return first + second

    elif operator == "-":
        return first - second

    elif operator == "x":
        return first * second

    elif operator == "÷":
        if second == 0:
            return "Error"
        else:
            return first / second

def operator_click(selected_operator):
    global first_number
    global operator
    global last_was_equals

    if display.get() == "":
        return

    if first_number is None:
        first_number = float(display.get())

    elif not last_was_equals:
        second_number = float(display.get())

        result = calculate(first_number, second_number, operator)

        if result == "Error":
            display.delete(0, "end")
            display.insert("end", "Error")
            return

        first_number = result

    operator = selected_operator
    display.delete(0, "end")
    last_was_equals = False

def equals_click():
    global first_number
    global operator
    global second_number
    global last_was_equals

    if first_number is None:
        return

    if display.get() != "" and not last_was_equals:

        try:
            second_number = float(display.get())

        except ValueError:
            display.delete(0, "end")
            display.insert("end", "Error")
            return

    elif second_number is None:
        return

    try:
        result = calculate(first_number, second_number, operator)

        if result == "Error":
            display.delete(0, "end")
            display.insert("end", "Error")
            return

        first_number = result

        display.delete(0, "end")
        display.insert("end", format_result(result))

        last_was_equals = True

    except:
        display.delete(0, "end")
        display.insert("end", "Error")

def keyboard_click(event):
    if event.char in "0123456789.":
        button_clicked(event.char)

    elif event.char in "+-":
        operator_click(event.char)

    elif event.char == "*":
        operator_click("x")

    elif event.char == "/":
        operator_click("÷")

    elif event.char == "%":
        percentage()

    elif event.keysym == "Return":
        equals_click()

    elif event.keysym == "BackSpace":
        backspace()

    elif event.keysym == "Escape":
        clear_display()

calculator.bind("<Key>", keyboard_click)

numbers = ["7", "8", "9",
           "4", "5", "6",
           "1", "2", "3",
           "00", "0"]

for i, number in enumerate(numbers):

    row = 5 + i // 3
    column = i % 3

    button = Button(
        calculator,
        text=number,
        fg="white",
        bg="#404040",
        font=("Arial", 18),
        command=lambda n=number: button_clicked(n)
    )

    button.grid(row=row, column=column, sticky="nsew")

button1 = Button(calculator, text="AC", fg="white", bg="#404040",font=("Arial", 18), command=clear_display)
button1.grid(row=4, column=0, sticky="nsew")
button2 = Button(calculator, text="⌫", fg="white", bg="#404040",font=("Arial", 18), command=backspace)
button2.grid(row=4, column=1, sticky="nsew")
button3 = Button(calculator, text="%", fg="white", bg="#404040",font=("Arial", 18), command=percentage)
button3.grid(row=4, column=2, sticky="nsew")

button19 = Button(calculator, text=".", fg="white", bg="#404040",font=("Arial", 18), command=decimal_click)
button19.grid(row=8, column=2, sticky="nsew")
button20 = Button(calculator, text="=", fg="black", bg="#349ECB",font=("Arial", 18), command=equals_click)
button20.grid(row=8, column=3, sticky="nsew")

operators = ["÷", "x", "-", "+"]

for i, operator in enumerate(operators):
    row = 4 + i

    button = Button(
        calculator,
        text=operator,
        fg="white",
        bg="#404040",
        font=("Arial", 18),
        command=lambda op=operator: operator_click(op)
    )

    button.grid(row=row, column=3, sticky="nsew")

calculator.mainloop()