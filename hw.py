import tkinter as tk
from tkinter import ttk

# Function to evaluate password strength
def check_strength():
    password = entry_password.get()
    length = len(password)
    
    if length <= 5:
        strength = "Weak"
        color = "red"
    elif 6 <= length <= 8:
        strength = "Medium"
        color = "yellow"
    elif 9 <= length <= 12:
        strength = "Strong"
        color = "light green"
    else:  # length > 12
        strength = "Very Strong"
        color = "dark green"
    
    label_result.config(text=f"Password Strength: {strength}", fg=color)

# Create main window
root = tk.Tk()
root.title("Length Converter App")
root.geometry("400x400")

# Heading label
ttk.Label(root, text="Password Strength Checker", font=("Arial", 16, "bold")).pack(pady=20)

# Password entry
ttk.Label(root, text="Enter Password:").pack(pady=5)
entry_password = ttk.Entry(root, show="*", width=30)
entry_password.pack(pady=5)

# Check button
ttk.Button(root, text="Check Strength", command=check_strength).pack(pady=10)

# Result label
label_result = ttk.Label(root, text="Password Strength: ", font=("Arial", 14))
label_result.pack(pady=20)

# Start the Tkinter event loop
root.mainloop()
