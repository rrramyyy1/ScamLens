import sqlite3
from datetime import datetime

def init_db():
    conn = sqlite3.connect('scamlens.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS logs
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  text TEXT,
                  score INTEGER,
                  level TEXT,
                  timestamp TEXT)''')
    conn.commit()
    conn.close()

def log_analysis(text, score, level):
    conn = sqlite3.connect('scamlens.db')
    c = conn.cursor()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    # بنخزن أول 100 حرف بس من النص للخصوصية
    snippet = text[:100] if text else ""
    c.execute("INSERT INTO logs (text, score, level, timestamp) VALUES (?, ?, ?, ?)",
              (snippet, score, level, timestamp))
    conn.commit()
    conn.close()

def get_stats():
    conn = sqlite3.connect('scamlens.db')
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM logs")
    total = c.fetchone()[0]
    c.execute("SELECT COUNT(*) FROM logs WHERE score >= 70")
    high_risk = c.fetchone()[0]
    c.execute("SELECT text, score, level, timestamp FROM logs ORDER BY id DESC LIMIT 5")
    recent = c.fetchall()
    conn.close()
    return total, high_risk, recent

# تهيئة قاعدة البيانات أول ما الملف يشتغل
init_db()