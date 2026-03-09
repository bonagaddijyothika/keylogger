import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import smtplib
from email.message import EmailMessage

# ---------------- GLOBAL VARIABLES ----------------
logging_active = False
key_count = 0
LOG_FILE = "keylogs.txt"

# ---------------- KEY LOGGING ----------------
def start_logging():
    global logging_active
    consent = messagebox.askyesno(
        "Consent",
        "This application records keystrokes for educational purposes.\nDo you agree?"
    )
    if consent:
        logging_active = True
        status_label.config(text="Status: Recording ON", fg="green")
    else:
        logging_active = False

def stop_logging():
    global logging_active
    logging_active = False
    status_label.config(text="Status: Recording OFF", fg="red")

def record_key(event):
    global key_count
    if logging_active:
        key = event.keysym
        time = datetime.now().strftime("%H:%M:%S")

        with open(LOG_FILE, "a") as file:
            file.write(f"Key: {key} | Time: {time}\n")

        key_count += 1
        count_label.config(text=f"Keys Recorded: {key_count}")

# ---------------- EMAIL SENDING ----------------
def send_email():
    try:
        sender_email = "YOUR_EMAIL@gmail.com"
        sender_password = "YOUR_APP_PASSWORD"
        receiver_email = receiver_entry.get()

        if receiver_email == "":
            messagebox.showerror("Error", "Enter receiver email")
            return

        msg = EmailMessage()
        msg["Subject"] = "Keylogger Log File (Educational Project)"
        msg["From"] = sender_email
        msg["To"] = receiver_email
        msg.set_content("Attached is the recorded keystroke log file.")

        with open(LOG_FILE, "rb") as file:
            msg.add_attachment(
                file.read(),
                maintype="text",
                subtype="plain",
                filename="keylogs.txt"
            )

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, sender_password)
        server.send_message(msg)
        server.quit()

        messagebox.showinfo("Success", "Log file sent successfully")

    except Exception as e:
        messagebox.showerror("Error", str(e))

# ---------------- GUI ----------------
root = tk.Tk()
root.title("Keylogger with Email (Educational)")
root.geometry("520x480")

text_area = tk.Text(root, height=10, width=55)
text_area.pack(pady=10)
text_area.bind("<Key>", record_key)

start_btn = tk.Button(root, text="Start Recording", command=start_logging)
start_btn.pack(pady=5)

stop_btn = tk.Button(root, text="Stop Recording", command=stop_logging)
stop_btn.pack(pady=5)

status_label = tk.Label(root, text="Status: Recording OFF", fg="red")
status_label.pack(pady=5)

count_label = tk.Label(root, text="Keys Recorded: 0")
count_label.pack(pady=5)

tk.Label(root, text="Receiver Email:").pack(pady=5)
receiver_entry = tk.Entry(root, width=40)
receiver_entry.pack(pady=5)

send_btn = tk.Button(root, text="Send Log File via Email", command=send_email)
send_btn.pack(pady=10)

root.mainloop()
sender_password = "uulw xupq prji jbtq"
