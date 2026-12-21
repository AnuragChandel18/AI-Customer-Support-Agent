import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "support.db")

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            order_id TEXT PRIMARY KEY,
            customer_id INTEGER NOT NULL,
            product_name TEXT NOT NULL,
            order_status TEXT NOT NULL,
            order_date TEXT,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS support_tickets (
            ticket_id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER NOT NULL,
            issue TEXT NOT NULL,
            status TEXT DEFAULT 'Open',
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS refunds (
            refund_id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id TEXT NOT NULL,
            refund_amount REAL NOT NULL,
            refund_status TEXT NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders(order_id)
        )
    """)

    conn.commit()
    conn.close()



def insert_sample_data():
    conn = get_connection()
    cursor = conn.cursor()

    # Insert customers
    cursor.executemany("""
        INSERT OR IGNORE INTO customers (customer_id, name, email)
        VALUES (?, ?, ?)
    """, [
        (1, "Rahul Sharma", "rahul@gmail.com"),
        (2, "Priya Verma", "priya@gmail.com"),
        (3, "Amit Singh", "amit@gmail.com")
    ])

    # Insert orders
    cursor.executemany("""
        INSERT OR IGNORE INTO orders
        (order_id, customer_id, product_name, order_status, order_date)
        VALUES (?, ?, ?, ?, ?)
    """, [
        ("ORD101", 1, "Laptop", "Shipped", "2026-12-15"),
        ("ORD102", 2, "Headphones", "Delivered", "2026-12-12"),
        ("ORD103", 3, "Keyboard", "Processing", "2026-12-18"),
        ("ORD104", 1, "Mouse", "Cancelled", "2026-12-10")
    ])

    # Insert refunds
    cursor.executemany("""
        INSERT OR IGNORE INTO refunds
        (refund_id, order_id, refund_amount, refund_status)
        VALUES (?, ?, ?, ?)
    """, [
        (1, "ORD104", 1500.00, "Completed"),
        (2, "ORD102", 2500.00, "Processing")
    ])

    conn.commit()
    conn.close()



def initialize_database():
    create_tables()
    insert_sample_data()
    print("Database initialized successfully!")






