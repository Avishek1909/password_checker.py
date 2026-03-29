import re
import secrets
import string
import tkinter as tk
from tkinter import ttk

# Generate strong password
def generate_password():
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    digits = string.digits
    special = "!@#$%^&*"
    all_chars = lower + upper + digits + special

    password = [
        secrets.choice(lower),
        secrets.choice(upper),
        secrets.choice(digits),
        secrets.choice(special)
    ]

    for _ in range(8):
        password.append(secrets.choice(all_chars))

    secrets.SystemRandom().shuffle(password)
    return "".join(password)


# Toggle show/hide
def toggle_password():
    if entry.cget('show') == '*':
        entry.config(show='')
        toggle_btn.config(text="🙈")
    else:
        entry.config(show='*')
        toggle_btn.config(text="👁️")


# Copy password
def copy_password():
    root.clipboard_clear()
    root.clipboard_append(suggestion_label.cget("text").replace("Suggested: ", ""))


# Check password
def check_password(event=None):
    password = entry.get()
    score = 0
    feedback = []

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Min 8 chars")

    if len(password) >= 12:
        score += 1

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Uppercase")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Lowercase")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Digit")

    if re.search(r"[!@#$%^&*(),.?\":|<>]", password):
        score += 1
    else:
        feedback.append("Special")

    # Progress bar
    progress['value'] = score

    # Strength text
    if score <= 3:
        result_label.config(text="Weak", fg="#ff4d4d")
    elif score <= 5:
        result_label.config(text="Medium", fg="#ffaa00")
    else:
        result_label.config(text="Strong", fg="#00cc66")

    # Feedback
    feedback_label.config(text=" • ".join(feedback) if feedback else "Perfect 👍")

    # Suggest password
    suggestion_label.config(text="Suggested: " + generate_password())


# Main window
root = tk.Tk()
root.title("Password Checker")
root.geometry("420x450")
root.configure(bg="#0f172a")  # Dark background

# Card Frame
card = tk.Frame(root, bg="#1e293b", bd=0)
card.place(relx=0.5, rely=0.5, anchor="center", width=350, height=380)

# Title
tk.Label(card, text="🔐 Password Checker",
         bg="#1e293b", fg="white",
         font=("Segoe UI", 14, "bold")).pack(pady=15)

# Entry frame
entry_frame = tk.Frame(card, bg="#1e293b")
entry_frame.pack(pady=10)

entry = tk.Entry(entry_frame, width=22, show="*",
                 font=("Segoe UI", 11),
                 bg="#334155", fg="white",
                 insertbackground="white",
                 relief="flat")
entry.pack(side="left", padx=5, ipady=6)

entry.bind("<KeyRelease>", check_password)

# Toggle button
toggle_btn = tk.Button(entry_frame, text="👁️",
                       command=toggle_password,
                       bg="#334155", fg="white",
                       relief="flat", cursor="hand2")
toggle_btn.pack(side="left")

# Progress bar
progress = ttk.Progressbar(card, length=250, maximum=6)
progress.pack(pady=15)

# Result
result_label = tk.Label(card, text="",
                        bg="#1e293b",
                        font=("Segoe UI", 12, "bold"))
result_label.pack()

# Feedback
feedback_label = tk.Label(card, text="",
                          bg="#1e293b", fg="#94a3b8",
                          font=("Segoe UI", 9))
feedback_label.pack(pady=5)

# Suggestion
suggestion_label = tk.Label(card, text="",
                            bg="#1e293b", fg="#38bdf8",
                            font=("Segoe UI", 10))
suggestion_label.pack(pady=10)

# Buttons frame
btn_frame = tk.Frame(card, bg="#1e293b")
btn_frame.pack(pady=10)

# Generate button
gen_btn = tk.Button(btn_frame, text="Generate 🔄",
                    command=lambda: suggestion_label.config(
                        text="Suggested: " + generate_password()),
                    bg="#2563eb", fg="white",
                    font=("Segoe UI", 10, "bold"),
                    relief="flat", padx=10, pady=5,
                    cursor="hand2")
gen_btn.pack(side="left", padx=5)

# Copy button
copy_btn = tk.Button(btn_frame, text="Copy 📋",
                     command=copy_password,
                     bg="#16a34a", fg="white",
                     font=("Segoe UI", 10, "bold"),
                     relief="flat", padx=10, pady=5,
                     cursor="hand2")
copy_btn.pack(side="left", padx=5)

root.mainloop()