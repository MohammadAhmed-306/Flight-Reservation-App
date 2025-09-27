
import os
import sqlite3
import sys

def get_db_path():
    """
    When running as a normal script: DB placed next to the script.
    When running as a bundled exe (PyInstaller --onefile), we want the DB
    to be next to the executable so it's writable. So:
    - if frozen -> use directory of sys.executable
    - else -> use directory of this file
    """
    if getattr(sys, "frozen", False):
        base_dir = os.path.dirname(sys.executable)
    else:
        base_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_dir, "flights.db")

def connect():
    path = get_db_path()
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = connect()
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS reservations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        flight_number TEXT NOT NULL,
        departure TEXT NOT NULL,
        destination TEXT NOT NULL,
        date TEXT NOT NULL,
        seat_number TEXT NOT NULL
    )
    """)
    conn.commit()
    conn.close()

def add_reservation(name, flight_number, departure, destination, date, seat_number):
    conn = connect()
    cur = conn.cursor()
    cur.execute("""
    INSERT INTO reservations (name, flight_number, departure, destination, date, seat_number)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (name, flight_number, departure, destination, date, seat_number))
    conn.commit()
    conn.close()

def get_all_reservations():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT * FROM reservations ORDER BY id DESC")
    rows = cur.fetchall()
    conn.close()
    return rows

def get_reservation(res_id):
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT * FROM reservations WHERE id = ?", (res_id,))
    row = cur.fetchone()
    conn.close()
    return row

def update_reservation(res_id, name, flight_number, departure, destination, date, seat_number):
    conn = connect()
    cur = conn.cursor()
    cur.execute("""
    UPDATE reservations
    SET name=?, flight_number=?, departure=?, destination=?, date=?, seat_number=?
    WHERE id = ?
    """, (name, flight_number, departure, destination, date, seat_number, res_id))
    conn.commit()
    conn.close()

def delete_reservation(res_id):
    conn = connect()
    cur = conn.cursor()
    cur.execute("DELETE FROM reservations WHERE id = ?", (res_id,))
    conn.commit()
    conn.close()
