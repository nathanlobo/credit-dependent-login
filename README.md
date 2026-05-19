# Login Tracker Application

A Python application with a system tray icon for user login tracking.

## Features

- Admin panel to add users with username and password
- System tray icon for login/logout
- Tracks login and logout times in SQLite database
- Auto-starts on user login

## Installation

1. Install Python 3.x
2. Install dependencies: `pip install -r requirements.txt`
3. Run the application: `python main.py`

## Auto-Start Configuration

To make the application start automatically when the user logs into Windows:

1. Build the executable: `pyinstaller --onefile main.py`
2. Copy `dist/main.exe` to the Startup folder: `C:\Users\<YourUsername>\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup`

Alternatively, create a shortcut to `main.exe` and place it in the Startup folder.

## Usage

- Right-click the tray icon to access menu.
- Use Admin Panel to add users.
- Login/Logout from the tray menu.
- Login times are stored in `login_tracker.db`