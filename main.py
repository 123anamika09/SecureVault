import os
from tkinter import *
from tkinter import filedialog, messagebox
from password_manager import hash_password, verify_password
from encryption import generate_key, encrypt_file, decrypt_file

# ------------------- Setup -------------------
root = Tk()
root.title("🛡️ SecureVault - File Encryption App")
root.geometry("480x400")
root.config(bg="#121212")

password_file = "password.txt"

# ------------------- Functions -------------------
def setup_password():
    """Set up master password (only once)"""
    if not os.path.exists(password_file):
        pwd = password_entry.get()
        if not pwd:
            messagebox.showerror("Error", "Enter a password!")
            return
        with open(password_file, "w") as f:
            f.write(hash_password(pwd))
        generate_key()
        messagebox.showinfo("Success", "Master password set successfully!")
        password_entry.delete(0, END)
    else:
        messagebox.showinfo("Info", "Password already set!")

def login():
    """Verify master password"""
    if not os.path.exists(password_file):
        messagebox.showwarning("Warning", "Please set a master password first!")
        return

    entered = password_entry.get()
    with open(password_file, "r") as f:
        stored_hash = f.read()

    if verify_password(stored_hash, entered):
        messagebox.showinfo("Success", "Access Granted!")
        open_vault_window()
    else:
        messagebox.showerror("Error", "Incorrect Password!")

def open_vault_window():
    """Main encryption/decryption window"""
    vault = Toplevel(root)
    vault.title("🔐 SecureVault Dashboard")
    vault.geometry("500x400")
    vault.config(bg="#1e1e1e")

    Label(vault, text="Select a File:", bg="#1e1e1e", fg="white", font=("Arial", 12)).pack(pady=10)
    filepath_var = StringVar()

    def browse_file():
        path = filedialog.askopenfilename(title="Select File")
        filepath_var.set(path)

    Entry(vault, textvariable=filepath_var, width=45).pack(pady=5)
    Button(vault, text="Browse", command=browse_file, bg="#444", fg="white").pack()

    def encrypt_action():
        path = filepath_var.get()
        if path:
            msg = encrypt_file(path)
            messagebox.showinfo("Success", msg)
        else:
            messagebox.showerror("Error", "Please select a file first!")

    def decrypt_action():
        path = filepath_var.get()
        if path:
            try:
                msg = decrypt_file(path)
                messagebox.showinfo("Success", msg)
            except Exception as e:
                messagebox.showerror("Error", "Invalid decryption key or file!")
        else:
            messagebox.showerror("Error", "Please select a file first!")

    Button(vault, text="Encrypt File", command=encrypt_action, bg="#007bff", fg="white", width=20).pack(pady=10)
    Button(vault, text="Decrypt File", command=decrypt_action, bg="#28a745", fg="white", width=20).pack(pady=5)
    Button(vault, text="Exit", command=vault.destroy, bg="#dc3545", fg="white", width=20).pack(pady=20)

# ------------------- UI -------------------
Label(root, text="🛡️ SecureVault", bg="#121212", fg="#00FFAA", font=("Helvetica", 20, "bold")).pack(pady=20)
Label(root, text="Enter Master Password:", bg="#121212", fg="white", font=("Arial", 12)).pack()

password_entry = Entry(root, show="*", width=30)
password_entry.pack(pady=10)

Button(root, text="Set Password", command=setup_password, bg="#444", fg="white", width=20).pack(pady=5)
Button(root, text="Login", command=login, bg="#00b894", fg="white", width=20).pack(pady=5)
Button(root, text="Exit", command=root.quit, bg="#e74c3c", fg="white", width=20).pack(pady=20)

Label(root, text="Made with ❤️ by Anamika", bg="#121212", fg="gray", font=("Arial", 9)).pack(side="bottom")

root.mainloop()
