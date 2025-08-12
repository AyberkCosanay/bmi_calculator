from tkinter import *

window = Tk()
window.title("BMI Calculator")
window.geometry("400x400")

Label(window, text="BMI Calculator", font=("Arial", 16)).grid(row=0, column=1)
Label(window, text="Enter your weight (kg) =", font=("Arial", 10)).grid(row=1, column=0)
Label(window, text="Enter your height (cm) =", font=("Arial", 10)).grid(row=2, column=0)

e1 = Entry(window)
e2 = Entry(window)

e1.grid(row=1, column=1)
e2.grid(row=2, column=1)

result_label = Label(window, text="", font=("Arial", 10))
result_label.grid(row=5, column=1)


def calculate():
    try:
        weight = float(e1.get())
        height = float(e2.get())
        bmi = weight / ((height / 100) ** 2)
        return round(bmi, 2)
    except ValueError:
        return None

def decision(bmi):
    if bmi is None:
        return "Please enter valid numbers!"
    if bmi < 16.0:
        return "You are severely underweight!"
    elif 16.0 <= bmi <= 18.4:
        return "You are underweight!"
    elif 18.5 <= bmi <= 24.9:
        return "You are normal!"
    elif 25.0 <= bmi <= 29.9:
        return "You are overweight!"
    elif 30.0 <= bmi <= 34.9:
        return "You are moderately obeses!"
    elif 35.0 <= bmi <= 39.9:
        return "You are severely obeses!"
    else:
        return "You are morbidly obeses!"

def show_result():
    bmi_value = calculate()
    message = decision(bmi_value)
    if bmi_value is not None:
        message = f"BMI: {bmi_value}. {message}"
    result_label.configure(text=message)



Button(window, text="Calculate", font=("Arial", 10), command=show_result).grid(row=4, column=1)



window.mainloop()
