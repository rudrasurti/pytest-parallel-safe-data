"""A tiny user store backed by SQLite. Stands in for the database layer of a real app."""
import sqlite3


class UserStore:
    def __init__(self, path: str):
        self.path = path
        with self._conn() as c:
            c.execute(
                "CREATE TABLE IF NOT EXISTS users ("
                "id INTEGER PRIMARY KEY AUTOINCREMENT,"
                "email TEXT NOT NULL UNIQUE,"
                "name TEXT NOT NULL)"
            )

    def _conn(self):
        conn = sqlite3.connect(self.path, timeout=30)
        return conn

    def create(self, email: str, name: str) -> int:
        with self._conn() as c:
            cur = c.execute("INSERT INTO users (email, name) VALUES (?, ?)", (email, name))
            return cur.lastrowid

    def get_by_email(self, email: str):
        with self._conn() as c:
            row = c.execute("SELECT id, email, name FROM users WHERE email = ?", (email,)).fetchone()
        return None if row is None else {"id": row[0], "email": row[1], "name": row[2]}

    def count(self) -> int:
        with self._conn() as c:
            return c.execute("SELECT COUNT(*) FROM users").fetchone()[0]

    def delete_by_email(self, email: str) -> None:
        with self._conn() as c:
            c.execute("DELETE FROM users WHERE email = ?", (email,))
