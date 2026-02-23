import csv
import os
import tkinter as tk
from tkinter import messagebox, simpledialog, Toplevel, Label, Entry, Button

FILE_NAME = "students.csv"

# Generate a new file
def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode='w', newline='', encoding='utf-8') as f:
            fieldnames = ["ID", "Full Name", "Math", "Literature", "English"]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()

# --- 1. Add student ---
def add_student_window():
    add_win = Toplevel()
    add_win.title("Add New Student")
    add_win.geometry("320x400")
    add_win.grab_set() 


    tk.Label(add_win, text="Fill Student Information", font=("Arial", 12, "bold")).pack(pady=10)
    
    fields = ["ID", "Full Name", "Math", "Literature", "English"]
    entries = {}

    for field in fields:
        tk.Label(add_win, text=f"{field}:").pack()
        ent = tk.Entry(add_win, width=30)
        ent.pack(pady=2)
        entries[field] = ent

    def save():
        try:
            s_id = entries["ID"].get().strip()
            name = entries["Full Name"].get().strip()
            m = float(entries["Math"].get())
            l = float(entries["Literature"].get())
            e = float(entries["English"].get())

            if not s_id or not name:
                messagebox.showwarning("Error", "ID and Name cannot be empty!")
                return
            
            if not all(0 <= g <= 10 for g in [m, l, e]):
                messagebox.showwarning("Error", "Grades must be between 0 and 10!")
                return

            # Check for duplicate ids
            with open(FILE_NAME, "r", encoding="utf-8") as f:
                if any(row['ID'] == s_id for row in csv.DictReader(f)):
                    messagebox.showerror("Error", f"ID {s_id} already exists!")
                    return

            with open(FILE_NAME, mode='a', newline='', encoding='utf-8') as f:
                csv.writer(f).writerow([s_id, name, m, l, e])
            
            messagebox.showinfo("Success", f"Added student {name} successfully!")
            add_win.destroy()
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers for grades!")

    tk.Button(add_win, text="Save Data", command=save, bg="#4CAF50", fg="white", font=("Arial", 10, "bold")).pack(pady=20)

# --- 2. List description ---
def display_students_gui():
    try:
        with open(FILE_NAME, mode='r', encoding='utf-8') as f:
            data = list(csv.DictReader(f))
        
        if not data:
            messagebox.showinfo("List", "Student list is empty.")
            return

        report = f"{'ID':<8} {'Full Name':<20} {'Math':<5} {'Lit':<5} {'Eng':<5}\n"
        report += "-" * 50 + "\n"
        for row in data:
            report += f"{row['ID']:<8} {row['Full Name']:<20} {row['Math']:<5} {row['Literature']:<5} {row['English']:<5}\n"
        
        messagebox.showinfo("Student Records", report)
    except Exception as e:
        messagebox.showerror("Error", f"Cannot read file: {e}")

# --- 3.Student search ---
def search_student_gui():
    query = simpledialog.askstring("Search", "Enter ID or Name to search:")
    if not query: return

    with open(FILE_NAME, mode='r', encoding='utf-8') as f:
        found = [r for r in csv.DictReader(f) if query.lower() in r['ID'].lower() or query.lower() in r['Full Name'].lower()]
    
    if found:
        res = f"Found {len(found)} student(s):\n\n"
        for r in found:
            res += f"ID: {r['ID']} - Name: {r['Full Name']} (M:{r['Math']} L:{r['Literature']} E:{r['English']})\n"
        messagebox.showinfo("Search Results", res)
    else:
        messagebox.showwarning("Not Found", "No matching students found.")

# --- 4.Delete student ---
def delete_student_gui():
    target_id = simpledialog.askstring("Delete", "Enter Student ID to delete:")
    if not target_id: return

    with open(FILE_NAME, mode='r', encoding='utf-8') as f:
        data = list(csv.DictReader(f))

    new_data = [row for row in data if row['ID'] != target_id]
    
    if len(new_data) == len(data):
        messagebox.showerror("Error", "Student ID not found.")
    else:
        confirm = messagebox.askyesno("Confirm", f"Are you sure you want to delete ID: {target_id}?")
        if confirm:
            with open(FILE_NAME, mode='w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=["ID", "Full Name", "Math", "Literature", "English"])
                writer.writeheader()
                writer.writerows(new_data)
            messagebox.showinfo("Success", "Student record deleted.")

# --- 5 & 6. Categorize and order students---
def show_statistics_gui():
    with open(FILE_NAME, mode="r", encoding="utf-8") as f:
        data = list(csv.DictReader(f))

    if not data:
        messagebox.showinfo("Stats", "No data available.")
        return

    counts = {"Excellent": 0, "Good": 0, "Average": 0, "Below Average": 0}
    for row in data:
        avg = (float(row['Math']) + float(row['Literature']) + float(row['English'])) / 3
        if avg >= 8: counts["Excellent"] += 1
        elif avg >= 6.5: counts["Good"] += 1
        elif avg >= 5: counts["Average"] += 1
        else: counts["Below Average"] += 1

    res = "--- ACADEMIC STATISTICS ---\n"
    for rank, count in counts.items():
        percent = (count / len(data)) * 100
        res += f"{rank}: {count} students ({percent:.1f}%)\n"
    
    messagebox.showinfo("Statistics", res)

# --- 7. Top 3 students ---
def rank_students_gui():
    with open(FILE_NAME, mode="r", encoding="utf-8") as f:
        data = list(csv.DictReader(f))

    if not data: return

    for row in data:
        row['Avg'] = round((float(row['Math']) + float(row['Literature']) + float(row['English'])) / 3, 2)

    data.sort(key=lambda x: x['Avg'], reverse=True)
    top_3 = data[:3]

    res = "--- TOP 3 STUDENTS ---\n\n"
    for i, row in enumerate(top_3, start=1):
        res += f"#{i} - {row['Full Name']} (Avg: {row['Avg']})\n"
    
    messagebox.showinfo("Ranking", res)