import tkinter as tk
import random

score = 0

def new_question():
    global a, b, op

    a = random.randint(1, 20)
    b = random.randint(1, 20)
    op = random.choice(["+", "-", "*"])

    question_label.config(text=str(a) + " " + op + " " + str(b))
    answer_entry.delete(0, tk.END)

def check_answer():
    global score

    try:
        user_answer = int(answer_entry.get())
    except:
        result_label.config(text="enter a number")
        return

    if op == "+":
        correct = a + b
    elif op == "-":
        correct = a - b
    else:
        correct = a * b

    if user_answer == correct:
        score = score + 1
        result_label.config(text="correct")
    else:
        result_label.config(text="wrong")

    score_label.config(text="score: " + str(score))

    new_question()

window = tk.Tk()
window.title("math practice")

question_label = tk.Label(window, font=("Arial", 20))
question_label.pack()

answer_entry = tk.Entry(window, font=("Arial", 20))
answer_entry.pack()

check_button = tk.Button(window, text="check", command=check_answer)
check_button.pack()

result_label = tk.Label(window, font=("Arial", 15))
result_label.pack()

score_label = tk.Label(window, text="score: 0", font=("Arial", 15))
score_label.pack()

new_question()

window.mainloop()