import sqlite3
from datetime import datetime
import uuid
import os

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'tracker.db')

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users
                 (id TEXT PRIMARY KEY, name TEXT, created_at TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS activity
                 (id INTEGER PRIMARY KEY, user_id TEXT, action TEXT, timestamp TEXT,
                  FOREIGN KEY(user_id) REFERENCES users(id))''')
    conn.commit()
    conn.close()

def get_all_users():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('SELECT id, name, created_at FROM users')
    users = c.fetchall()
    conn.close()
    return users

def add_user(name):
    user_id = str(uuid.uuid4())[:8]
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('INSERT INTO users VALUES (?, ?, ?)',
              (user_id, name, datetime.now().isoformat()))
    conn.commit()
    conn.close()
    return user_id

def log_activity(user_id, action='active'):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('INSERT INTO activity (user_id, action, timestamp) VALUES (?, ?, ?)',
              (user_id, action, datetime.now().isoformat()))
    conn.commit()
    conn.close()

def get_user_status(user_id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''SELECT timestamp FROM activity WHERE user_id=? 
                 ORDER BY timestamp DESC LIMIT 1''', (user_id,))
    row = c.fetchone()
    conn.close()
    
    if not row:
        return False, None
    
    last_time = datetime.fromisoformat(row[0])
    is_online = (datetime.now() - last_time).seconds < 300
    return is_online, row[0]

def get_user_history(user_id, limit=50):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''SELECT action, timestamp FROM activity WHERE user_id=? 
                 ORDER BY timestamp DESC LIMIT ?''', (user_id, limit))
    history = c.fetchall()
    conn.close()
    return history
