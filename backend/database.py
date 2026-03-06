import sqlite3

DB_NAME = "invoices.db"


def init_db():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS invoices (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        vendor TEXT,
        invoice_number TEXT,
        date TEXT,
        amount INTEGER
    )
    """)

    conn.commit()
    conn.close()


def save_invoice(data):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO invoices (vendor, invoice_number, date, amount) VALUES (?, ?, ?, ?)",
        (
            data["vendor"],
            data["invoice_number"],
            data["date"],
            data["amount"]
        )
    )

    invoice_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return invoice_id


def get_invoices():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM invoices")

    rows = cursor.fetchall()

    conn.close()

    return rows