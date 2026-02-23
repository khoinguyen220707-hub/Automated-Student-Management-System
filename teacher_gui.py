import tkinter as tk
from tkinter import messagebox
from students import (
    initialize_file,
    add_student_window, 
    display_students_gui, 
    search_student_gui, 
    delete_student_gui, 
    show_statistics_gui, 
    rank_students_gui
)

# Generate new file
initialize_file()

def handle_function_selection(choice):
    """Điều hướng các lựa chọn đến các hàm giao diện tương ứng."""
    if choice == 1:
        add_student_window()
    elif choice == 2:
        display_students_gui()
    elif choice == 3:
        search_student_gui()
    elif choice == 4:
        delete_student_gui()
    elif choice == 5:
        display_students_gui() 
    elif choice == 6:
        show_statistics_gui()
    elif choice == 7:
        rank_students_gui()
    else:
        messagebox.showerror("Error", "Feature not implemented yet.")

# Main Window
main_window = tk.Tk()
main_window.title("Teacher Management System (Pro)")
main_window.geometry("450x550")
main_window.configure(padx=20, pady=20)

# Lables
tk.Label(
    main_window, 
    text="Management Dashboard", 
    font=("Arial", 18, "bold"),
    fg="#2c3e50"
).pack(pady=(0, 20))

tk.Label(
    main_window, 
    text="Please select a management task:", 
    font=("Arial", 10, "italic")
).pack(pady=5)

# Menu controls
menu_options = [
    ("1. Add New Student (Form)", 1),
    ("2. Display Student List", 2),
    ("3. Search Student Records", 3),
    ("4. Delete Student Record", 4),
    ("5. View Grade Averages", 5),
    ("6. View Academic Statistics", 6),
    ("7. View Top 3 Students", 7),
]

# Button effect
for label, choice_id in menu_options:
    tk.Button(
        main_window, 
        text=label, 
        width=35, 
        font=("Arial", 10),
        cursor="hand2", 
        command=lambda n=choice_id: handle_function_selection(n)
    ).pack(pady=6)

# Exit button
tk.Button(
    main_window, 
    text="EXIT SYSTEM", 
    width=20, 
    bg="#ff4d4d",
    fg="white", 
    font=("Arial", 10, "bold"),
    command=main_window.quit
).pack(pady=30)

main_window.mainloop()