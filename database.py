import sqlite3
import json
from datetime import datetime

class Database:
    def __init__(self, db_path="data/results.db"):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS analysis_results (
                    id TEXT PRIMARY KEY,
                    filename TEXT,
                    query TEXT,
                    analysis TEXT,
                    timestamp DATETIME
                )
            ''')
            conn.commit()

    def save_result(self, result_id, filename, query, analysis):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO analysis_results (id, filename, query, analysis, timestamp)
                VALUES (?, ?, ?, ?, ?)
            ''', (result_id, filename, query, analysis, datetime.now().isoformat()))
            conn.commit()

    def get_result(self, result_id):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM analysis_results WHERE id = ?', (result_id,))
            return cursor.fetchone()
