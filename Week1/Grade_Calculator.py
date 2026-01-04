import tkinter as tk

def calculate():
    m1 = int(e1.get())
    m2 = int(e2.get())
    m3 = int(e3.get())

    total = m1 + m2 + m3
    avg = total / 3

    if avg >= 75:
        grade = "A"
    elif avg >= 60:
        grade = "B"
    elif avg >= 50:
        grade = "C"
    elif avg >= 35:
        grade = "D"
    else:
        grade = "Fail"

    result.config(text="Total: " + str(total) +
                   "\nAverage: " + format(avg, ".2f") +
                   "\nGrade: " + grade)


# Window
root = tk.Tk()
root.title("Grade Calculator")
root.geometry("300x300")

# Labels and Entries
tk.Label(root, text="Subject 1").pack()
e1 = tk.Entry(root)
e1.pack()

tk.Label(root, text="Subject 2").pack()
e2 = tk.Entry(root)
e2.pack()

tk.Label(root, text="Subject 3").pack()
e3 = tk.Entry(root)
e3.pack()

# Button
tk.Button(root, text="Calculate", command=calculate).pack(pady=10)

# Result
result = tk.Label(root, text="")
result.pack()

root.mainloop()