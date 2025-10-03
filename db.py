import sqlite3

DATABASE = "restaurant.db"

def get_connection():
    conn = sqlite3.connect(DATABASE)
    return conn

def setup_database():
    conn = get_connection()
    c = conn.cursor()

    # Tables
    c.execute('''
        CREATE TABLE IF NOT EXISTS tables (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE,
            status TEXT
        )
    ''')

    c.execute('''
        CREATE TABLE IF NOT EXISTS menu_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE,
            price REAL
        )
    ''')

    c.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            table_id INTEGER,
            status TEXT,
            total REAL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(table_id) REFERENCES tables(id)
        )
    ''')

    c.execute('''
        CREATE TABLE IF NOT EXISTS order_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER,
            menu_item_id INTEGER,
            quantity INTEGER,
            FOREIGN KEY(order_id) REFERENCES orders(id),
            FOREIGN KEY(menu_item_id) REFERENCES menu_items(id)
        )
    ''')

    conn.commit()
    conn.close()

def init_sample_data():
    conn = get_connection()
    c = conn.cursor()
    
    # Add tables
    tables = ['Table 1', 'Table 2', 'Table 3', 'Table 4']
    for t in tables:
        c.execute("INSERT OR IGNORE INTO tables (name, status) VALUES (?, ?)", (t, 'available'))

    # Add menu items
    menu = [
        ("Burger", 100.0),
        ("Pizza", 200.0),
        ("Pasta", 150.0),
        ("Sandwich", 80.0),
        ("Salad", 90.0)
    ]

    for item in menu:
        c.execute("INSERT OR IGNORE INTO menu_items (name, price) VALUES (?, ?)", item)
    
    conn.commit()
    conn.close()
