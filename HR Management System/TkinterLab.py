import tkinter as tk
from tkinter import messagebox
import re

# ---------------- WINDOW ----------------
root = tk.Tk()
root.title("HR Management System")
root.geometry("650x600")
root.configure(bg="#2c3e50")  # Dark background

# ---------------- HEADER ----------------
header = tk.Label(root,
                  text="Employee Registration & Salary Utility System",
                  bg="#34495e",
                  fg="white",
                  font=("Helvetica", 16, "bold"),
                  pady=10)
header.pack(fill="x")

# ---------------- NOTICE ----------------
notice_frame = tk.Frame(root, bg="#ecf0f1")
notice_frame.pack(fill="x", padx=10, pady=10)

notice_label = tk.Label(notice_frame,
                        text="Welcome to Employee Registration and Salary Utility System",
                        bg="#ecf0f1",
                        fg="#2c3e50",
                        font=("Arial", 11, "bold"))

notice_label.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
notice_frame.grid_columnconfigure(0, weight=1)

# ---------------- FORM SECTION ----------------
form_title = tk.Label(root,
                      text="Employee Registration",
                      bg="#2c3e50",
                      fg="white",
                      font=("Arial", 14, "bold"))
form_title.pack(pady=5)

form_frame = tk.Frame(root, bg="#ecf0f1", bd=2, relief="groove")
form_frame.pack(padx=20, pady=10, fill="x")

# Labels + Entries
labels = ["First Name", "Last Name", "Email", "Department"]
entries = []

for i, text in enumerate(labels):
    tk.Label(form_frame, text=text,
             bg="#ecf0f1",
             font=("Arial", 10, "bold")).grid(row=i, column=0, padx=10, pady=8, sticky="w")

    entry = tk.Entry(form_frame, width=30, bd=2, relief="solid")
    entry.grid(row=i, column=1, padx=10, pady=8)
    entries.append(entry)

fname, lname, email, dept = entries

# ---------------- VALIDATION ----------------
def validate_email(mail):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, mail)

def submit_form():
    if not fname.get() or not lname.get() or not email.get() or not dept.get():
        messagebox.showerror("Error", "All fields are required!")
        return

    if any(char.isdigit() for char in fname.get()) or any(char.isdigit() for char in lname.get()):
        messagebox.showerror("Error", "Names must not contain numbers!")
        return

    if not validate_email(email.get()):
        messagebox.showerror("Error", "Invalid email format!")
        return

    messagebox.showinfo("Success", "Employee Registered Successfully!")

def clear_form():
    for entry in entries:
        entry.delete(0, tk.END)

# ---------------- BUTTONS ----------------
btn_frame = tk.Frame(form_frame, bg="#ecf0f1")
btn_frame.grid(row=5, columnspan=2, pady=10)

tk.Button(btn_frame, text="Submit",
          bg="#27ae60", fg="white",
          width=10, command=submit_form).grid(row=0, column=0, padx=5)

tk.Button(btn_frame, text="Clear",
          bg="#f39c12", fg="white",
          width=10, command=clear_form).grid(row=0, column=1, padx=5)

tk.Button(btn_frame, text="Exit",
          bg="#e74c3c", fg="white",
          width=10, command=root.destroy).grid(row=0, column=2, padx=5)

# ---------------- CALCULATOR SECTION ----------------
calc_title = tk.Label(root,
                      text="Salary Calculator",
                      bg="#2c3e50",
                      fg="white",
                      font=("Arial", 14, "bold"))
calc_title.pack(pady=5)

calc_frame = tk.Frame(root, bg="#ecf0f1", bd=2, relief="groove")
calc_frame.pack(padx=20, pady=10, fill="x")

tk.Label(calc_frame, text="Daily Wage",
         bg="#ecf0f1", font=("Arial", 10, "bold")).grid(row=0, column=0, padx=10, pady=8)

wage_entry = tk.Entry(calc_frame, width=25, bd=2)
wage_entry.grid(row=0, column=1)

tk.Label(calc_frame, text="Working Days",
         bg="#ecf0f1", font=("Arial", 10, "bold")).grid(row=1, column=0, padx=10, pady=8)

days_entry = tk.Entry(calc_frame, width=25, bd=2)
days_entry.grid(row=1, column=1)

def calculate_salary():
    try:
        wage = float(wage_entry.get())
        days = int(days_entry.get())
        total = wage * days
        result_label.config(text=f"Total Salary: Rs. {total}")
    except:
        messagebox.showerror("Error", "Enter valid numeric values!")

tk.Button(calc_frame, text="Calculate Salary",
          bg="#2980b9", fg="white",
          width=20, command=calculate_salary).grid(row=2, columnspan=2, pady=10)

result_label = tk.Label(calc_frame,
                        text="",
                        bg="#ecf0f1",
                        fg="#2c3e50",
                        font=("Arial", 12, "bold"))
result_label.grid(row=3, columnspan=2)

# ---------------- RUN ----------------
root.mainloop()