import tkinter as tk
from tkinter import messagebox
import random
import string

# Function to generate password
def generate_password():
    try:
        length = int(length_entry.get())

        if length < 3:
            messagebox.showerror("Error", "Password length must be at least 3")
            return

        uppercase = string.ascii_uppercase
        lowercase = string.ascii_lowercase
        numbers = string.digits

        all_characters = uppercase + lowercase + numbers

        password = []

        password.append(random.choice(uppercase))
        password.append(random.choice(lowercase))
        password.append(random.choice(numbers))

        while len(password) < length:
            password.append(random.choice(all_characters))

        random.shuffle(password)

        final_password = ""
        for ch in password:
            final_password += ch

        result_entry.config(state="normal")
        result_entry.delete(0, tk.END)
        result_entry.insert(0, final_password)
        result_entry.config(state="readonly")

    except ValueError:
        messagebox.showerror("Error", "Enter a valid number")

# GUI Window
root = tk.Tk()
root.title("Password Generator")
root.geometry("400x300")
root.configure(bg="lightblue")

title = tk.Label(
    root,
    text="PASSWORD GENERATOR",
    font=("Arial", 16, "bold"),
    bg="lightblue"
)
title.pack(pady=10)

tk.Label(
    root,
    text="Enter Password Length",
    font=("Arial", 12),
    bg="lightblue"
).pack()

length_entry = tk.Entry(root, width=20, font=("Arial", 12))
length_entry.pack(pady=5)

generate_button = tk.Button(
    root,
    text="Generate Password",
    command=generate_password,
    bg="green",
    fg="white",
    font=("Arial", 11, "bold")
)
generate_button.pack(pady=10)

tk.Label(
    root,
    text="Generated Password",
    font=("Arial", 12),
    bg="lightblue"
).pack()

result_entry = tk.Entry(root, width=30, font=("Arial", 12))
result_entry.pack(pady=5)

root.mainloop()

