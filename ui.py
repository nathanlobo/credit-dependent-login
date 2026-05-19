import tkinter as tk
from tkinter import messagebox

class LoginWindow:
    def __init__(self, db, on_login):
        self.db = db
        self.on_login = on_login
        self.root = tk.Tk()
        self.root.title("Login")
        tk.Label(self.root, text="Username:").pack()
        self.username_entry = tk.Entry(self.root)
        self.username_entry.pack()
        tk.Label(self.root, text="Password:").pack()
        self.password_entry = tk.Entry(self.root, show="*")
        self.password_entry.pack()
        tk.Button(self.root, text="Login", command=self.login).pack()

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        user_id = self.db.verify_user(username, password)
        if user_id:
            self.on_login(user_id)
            self.root.destroy()
        else:
            messagebox.showerror("Error", "Invalid credentials")

    def show(self):
        self.root.mainloop()

class AdminWindow:
    def __init__(self, db):
        self.db = db
        self.root = tk.Tk()
        self.root.title("Admin Panel")
        tk.Label(self.root, text="Add User").pack()
        tk.Label(self.root, text="Username:").pack()
        self.username_entry = tk.Entry(self.root)
        self.username_entry.pack()
        tk.Label(self.root, text="Password:").pack()
        self.password_entry = tk.Entry(self.root, show="*")
        self.password_entry.pack()
        tk.Button(self.root, text="Add", command=self.add_user).pack()
        self.user_list = tk.Listbox(self.root)
        self.user_list.pack()
        self.load_users()

    def add_user(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        if self.db.add_user(username, password):
            messagebox.showinfo("Success", "User added")
            self.load_users()
        else:
            messagebox.showerror("Error", "User already exists")

    def load_users(self):
        self.user_list.delete(0, tk.END)
        for user in self.db.get_users():
            self.user_list.insert(tk.END, user[1])

    def show(self):
        self.root.mainloop()