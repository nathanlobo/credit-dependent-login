import sqlite3
import bcrypt

class Database:
    def __init__(self, db_path='login_tracker.db'):
        self.conn = sqlite3.connect(db_path)
        self.create_tables()

    def create_tables(self):
        self.conn.execute('''CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT UNIQUE,
            password_hash TEXT
        )''')
        self.conn.execute('''CREATE TABLE IF NOT EXISTS sessions (
            id INTEGER PRIMARY KEY,
            user_id INTEGER,
            login_time TEXT,
            logout_time TEXT,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )''')
        self.conn.commit()

    def add_user(self, username, password):
        hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
        try:
            self.conn.execute('INSERT INTO users (username, password_hash) VALUES (?, ?)', (username, hash))
            self.conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False

    def verify_user(self, username, password):
        cursor = self.conn.execute('SELECT id, password_hash FROM users WHERE username = ?', (username,))
        row = cursor.fetchone()
        if row and bcrypt.checkpw(password.encode(), row[1]):
            return row[0]
        return None

    def start_session(self, user_id):
        import datetime
        time = datetime.datetime.now().isoformat()
        self.conn.execute('INSERT INTO sessions (user_id, login_time) VALUES (?, ?)', (user_id, time))
        self.conn.commit()
        return self.conn.lastrowid

    def end_session(self, session_id):
        import datetime
        time = datetime.datetime.now().isoformat()
        self.conn.execute('UPDATE sessions SET logout_time = ? WHERE id = ?', (time, session_id))
        self.conn.commit()

    def get_users(self):
        cursor = self.conn.execute('SELECT id, username FROM users')
        return cursor.fetchall()