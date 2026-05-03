import tkinter as tk

# Function to check password strength
def check_strength():
    password = entry.get()
    length = len(password)

    if length <= 5:
        result_label.config(text="Weak", fg="red")
    elif 6 <= length <= 8:
        result_label.config(text="Medium", fg="yellow")
    elif 9 <= length <= 12:
        result_label.config(text="Strong", fg="light green")
    else:  # length > 12
        result_label.config(text="Very Strong", fg="green")


# Create window
root = tk.Tk()
root.title("Length Converter App")  # As required
root.geometry("400x400")

# Title Label
title_label = tk.Label(root, text="Password Strength Checker", font=("Arial", 16))
title_label.pack(pady=20)

# Entry box
entry = tk.Entry(root, show="*", font=("Arial", 14))
entry.pack(pady=10)

# Button
check_button = tk.Button(root, text="Check Strength", command=check_strength)
check_button.pack(pady=10)

# Result Label
result_label = tk.Label(root, text="", font=("Arial", 14))
result_label.pack(pady=20)

# Run app
root.mainloop()