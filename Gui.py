import tkinter as tk 
from checker import check_requirements
from checker import calculate_score
from checker import check_strength
from checker import check_common_password

#main window creation
window = tk.Tk()
window.title("Password Security Analyzer")
window.geometry("500x450")
window.configure(bg="#0f172a")

#function

def analyze_password():
    password = pass_entry.get()

    length, uppercase, lowercase, num, special = check_requirements(password)

    score = calculate_score(length, uppercase, lowercase, num, special)

    strength = check_strength(length, score)

    common = check_common_password(password)

    # Common password detection
    if common:
        strength = "Weak Password"

    # Display results
    result_label.config(
        text=f"Password length: {length}\n"
             f"Uppercase: {uppercase}\n"
             f"Lowercase: {lowercase}\n"
             f"Numbers: {num}\n"
             f"Special characters: {special}\n"
             f"Common password: {common}\n"
             f"Score: {score}/5\n"
             f"Status: {strength}"
    )

    # Dynamic password strength colors
    if strength == "Weak Password":
        result_label.config(fg="red")

    elif strength == "Medium Password":
        result_label.config(fg="orange")

    elif strength == "Strong Password":
        result_label.config(fg="lightgreen")

    else:
        result_label.config(fg="#22c55e")


def toggle_password():

    if show_var.get():
        pass_entry.config(show="")

    else:
        pass_entry.config(show="*")

def clear_password():
    pass_entry.delete(0, tk.END)

    result_label.config(text="Results will appear here",fg="white" )

    show_var.set(False)
    pass_entry.config(show="*")

    pass_entry.focus()



#labels (title)
title = tk.Label(window,text="Password Security Analyzer",font=("arial",20,"bold"),bg="#0f172a",fg="white")
title.pack(pady=20)

#pass_entry
pass_entry = tk.Entry(window,font=("arial",16),width=25,show="*")
pass_entry.pack(pady=10)

# Show password checkbox
show_var = tk.BooleanVar()

show_check = tk.Checkbutton(window,text="Show Password",variable=show_var,command=toggle_password,bg="#0f172a",fg="white",selectcolor="#0f172a",activebackground="#0f172a",activeforeground="white")
show_check.pack()

#check_button
check_butt = tk.Button(window,text="Analyze password",font=("arial",12),bg="#2563eb",fg="white",command=analyze_password)
check_butt.pack(pady=15)

result_label = tk.Label(window,text="Results will appear here",font=("Arial", 12),bg="#0f172a",fg="white",justify="left")

result_label.pack(pady=10)

clear_butt = tk.Button(window,text="Clear",font=("Arial", 12),bg="#475569",fg="white",width=15,command=clear_password)
clear_butt.pack(pady=10)




window.mainloop()
