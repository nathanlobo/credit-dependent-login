from database import Database
from tray import SystemTray
import threading

def main():
    db = Database()

    def on_login(user_id):
        pass  # Maybe update tray

    def on_logout():
        pass

    tray = SystemTray(db, on_login, on_logout, None)

    # Show login on start
    threading.Thread(target=show_initial_login, args=(db, tray)).start()

    tray.run()

def show_initial_login(db, tray):
    from ui import LoginWindow
    def handle_login(user_id):
        tray.handle_login(user_id)
    login_win = LoginWindow(db, handle_login)
    login_win.show()

if __name__ == "__main__":
    main()