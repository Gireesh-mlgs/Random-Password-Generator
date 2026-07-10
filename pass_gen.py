import tkinter as tk
from tkinter import messagebox
import secrets
import string

def generate_password():
    try:
        length = int(entry.get())
        if length < 4:
            messagebox.showerror("Error", "Minimum length is 4")
            return

        characters = string.ascii_letters + string.digits + string.punctuation
        password = ''.join(secrets.choice(characters) for _ in range(length))

        output.config(state="normal")
        output.delete(0, tk.END)
        output.insert(0, password)
        output.config(state="readonly")

    except ValueError:
        messagebox.showerror("Error", "Enter a valid number")

root = tk.Tk()
root.title("Password Generator")
root.geometry("400x200")

tk.Label(root, text="Password Length").pack(pady=5)

entry = tk.Entry(root)
entry.pack()

tk.Button(root, text="Generate", command=generate_password).pack(pady=10)

output = tk.Entry(root, width=40)
output.pack()

root.mainloop()