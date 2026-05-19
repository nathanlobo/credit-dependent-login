import pystray
from PIL import Image
import threading
from tkinter import messagebox

class SystemTray:
    def __init__(self, db, on_login, on_logout, show_admin):
        self.db = db
        self.on_login = on_login
        self.on_logout = on_logout
        self.show_admin = show_admin
        self.current_user = None
        self.session_id = None
        # Create a simple icon
        image = Image.new('RGB', (64, 64), color='blue')
        self.icon = pystray.Icon("Login Tracker", image, menu=self.create_menu())

    def create_menu(self):
        return pystray.Menu(
            pystray.MenuItem("Login", self.login_action),
            pystray.MenuItem("Logout", self.logout_action),
            pystray.MenuItem("Admin Panel", self.admin_action),
            pystray.MenuItem("Exit", self.exit_action)
        )

    def login_action(self, icon, item):
        if self.current_user:
            messagebox.showinfo("Info", "Already logged in")
            return
        # Show login window in a thread
        threading.Thread(target=self.show_login).start()

    def show_login(self):
        from ui import LoginWindow
        login_win = LoginWindow(self.db, self.handle_login)
        login_win.show()

    def handle_login(self, user_id):
        self.current_user = user_id
        self.session_id = self.db.start_session(user_id)
        self.icon.notify("Logged in", "Login Tracker")

    def logout_action(self, icon, item):
        if not self.current_user:
            messagebox.showinfo("Info", "Not logged in")
            return
        self.db.end_session(self.session_id)
        self.current_user = None
        self.session_id = None
        self.icon.notify("Logged out", "Login Tracker")
        self.on_logout()

    def admin_action(self, icon, item):
        threading.Thread(target=self.show_admin_thread).start()

    def show_admin_thread(self):
        from ui import AdminWindow
        admin_win = AdminWindow(self.db)
        admin_win.show()

    def exit_action(self, icon, item):
        self.icon.stop()

    def run(self):
        self.icon.run()