import tkinter as tk
import random

students = [
    "Aayusha",
    "Salina",
    "Samikshya",
    "Aashriya",
    "Parisa"
]

def lucky_draw():
    winner = random.choice(students)
    result.config(text="Selected Student: " + winner)

window = tk.Tk()
window.title("Lucky Draw")
window.geometry("300x200")

title = tk.Label(window, text="Student Lucky Draw", font=("Arial", 14))
title.pack(pady=10)

button = tk.Button(window, text="Select Student", command=lucky_draw)
button.pack(pady=10)

result = tk.Label(window, text="", font=("Arial", 12))
result.pack(pady=10)

window.mainloop()
