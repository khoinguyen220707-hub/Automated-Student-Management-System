import tkinter as tk
from tkinter import messagebox
import csv
import smtplib
import os
from email.mime.text import MIMEText
from dotenv import load_dotenv

load_dotenv()

APP_PASSWORD = os.getenv("GMAIL_PASSWORD")
SENDER_EMAIL = "khoinguyen220707@gmail.com"
DATABASE_FILE = "students.csv"

def find_student_record(student_id, full_name):
    """Tìm kiếm học sinh dựa trên tiêu đề cột tiếng Anh mới."""
    if not os.path.exists(DATABASE_FILE):
        return None
        
    with open(DATABASE_FILE, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["ID"] == student_id and row["Full Name"].lower() == full_name.lower():
                return row
    return None

def send_grade_email(student_data, recipient_email):
    """Gửi email báo điểm chuyên nghiệp qua SMTP."""
    subject = f"Official Academic Report: {student_data['Full Name']}"
    body = f"""\
Dear Parent/Guardian,

This is an automated academic report for student {student_data['Full Name']} (ID: {student_data['ID']}):

- Mathematics: {student_data['Math']}
- Literature: {student_data['Literature']}
- English: {student_data['English']}

Please contact the school office if you have any questions.

Best regards,
Automated Student Management System"""

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = SENDER_EMAIL
    msg["To"] = recipient_email

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=10) as server:
            server.login(SENDER_EMAIL, APP_PASSWORD)
            server.send_message(msg)
        return True
    except Exception as e:
        print(f"Technical Error: {repr(e)}")
        return False

def handle_email_request():
    """Xử lý yêu cầu gửi email và cập nhật giao diện."""
    s_id = entry_id.get().strip()
    name = entry_name.get().strip()
    email = entry_email.get().strip()

    if not all([s_id, name, email]):
        messagebox.showwarning("Missing Data", "Please fill in all fields.")
        return

    student = find_student_record(s_id, name)
    
    if student:
        # Notifications
        if send_grade_email(student, email):
            messagebox.showinfo("Success", f"Grade report successfully sent to {email}.")
            # Xóa trắng form sau khi gửi thành công
            entry_name.delete(0, tk.END)
            entry_id.delete(0, tk.END)
            entry_email.delete(0, tk.END)
        else:
            messagebox.showerror("Error", "Failed to send email. Check connection or credentials.")
    else:
        messagebox.showerror("Not Found", "No matching student record found.")

# --- UI Setup ---
portal_win = tk.Tk()
portal_win.title("Parent Portal - Grade Inquiry")
portal_win.geometry("450x420")
portal_win.configure(padx=30, pady=30)

# Header
tk.Label(portal_win, text="Grade Inquiry System", font=("Arial", 16, "bold"), fg="#1976D2").pack(pady=(0, 20))

# Entry Fields
labels = ["Student Full Name:", "Student ID:", "Parent Email Address:"]
entries = []

for label_text in labels:
    tk.Label(portal_win, text=label_text, font=("Arial", 10)).pack(anchor="w")
    ent = tk.Entry(portal_win, width=50, font=("Arial", 10))
    ent.pack(pady=(5, 15))
    entries.append(ent)

entry_name, entry_id, entry_email = entries

# Action Button
tk.Button(
    portal_win, 
    text="SEND GRADES TO EMAIL", 
    bg="#2196F3", 
    fg="white", 
    font=("Arial", 10, "bold"),
    padx=10,
    pady=8,
    cursor="hand2",
    command=handle_email_request
).pack(pady=20)

portal_win.mainloop()