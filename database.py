import sqlite3
from pathlib import Path
from dyremad import Dyremad

BASE_DIR = Path(__file__).resolve().parent
DB_FILE = str((BASE_DIR / "database.db").resolve())


class Database:
    """Database class handles database connections and queries.
       Uses class Dyremad as datatype for method parameters and return values.
    """

    def __init__(self, db_file: str = DB_FILE):
        self.db_file = db_file

    def _connect(self):
        """Internal method that creates and returns connection"""
        conn = sqlite3.connect(self.db_file)
        conn.row_factory = sqlite3.Row
        return conn

    def _execute(self, query: str, params: tuple):
        """Internal method that executes INSERT/UPDATE/DELETE"""
        conn = self._connect()
        try:
            conn.execute(query, params)
            conn.commit()
        finally:
            conn.close()

    def _run_query(self, query: str, params: tuple):
        """Internal method that runs SELECT queries"""
        conn = self._connect()
        try:
            cur = conn.execute(query, params)
            rows = cur.fetchall()
        finally:
            conn.close()
        return {"rows": [dict(r) for r in rows]}

    def insert(self, dyremad: Dyremad) -> None:
        """Inserts a Dyremad instance"""
        query = """
            INSERT INTO products (pid, name, brand, weight)
            VALUES (?, ?, ?, ?)
        """
        params = (dyremad.pid, dyremad.name, dyremad.brand, dyremad.weight)
        self._execute(query, params)

    def load(self, pid: int) -> Dyremad | None:
        """Returns single Dyremad instance"""
        query = "SELECT pid, name, brand, weight FROM products WHERE pid = ?"
        d = self._run_query(query, (pid,))

        if not d["rows"]:
            return None

        r = d["rows"][0]
        return Dyremad(r["pid"], r["name"], r["brand"], r["weight"])

    def load_all(self):
        """Returns all products as a list of Dyremad instances"""
        query = "SELECT pid, name, brand, weight FROM products"
        d = self._run_query(query, ())
        l = []

        for r in d["rows"]:
            l.append(Dyremad(r["pid"], r["name"], r["brand"], r["weight"]))

        return l

    def search(self, term: str):
        """Searches by name or brand"""
        query = """
            SELECT pid, name, brand, weight
            FROM products
            WHERE name LIKE ? OR brand LIKE ?
        """
        like_term = f"%{term}%"
        d = self._run_query(query, (like_term, like_term))
        l = []

        for r in d["rows"]:
            l.append(Dyremad(r["pid"], r["name"], r["brand"], r["weight"]))

        return l

    def delete(self, dyremad: Dyremad) -> None:
        """Deletes a Dyremad instance"""
        query = "DELETE FROM products WHERE pid = ?"
        self._execute(query, (dyremad.pid,))

    def update(self, pid: int, dyremad: Dyremad) -> None:
        """Updates a Dyremad instance"""
        query = """
            UPDATE products
            SET name = ?, brand = ?, weight = ?
            WHERE pid = ?
        """
        params = (dyremad.name, dyremad.brand, dyremad.weight, pid)
        self._execute(query, params)

