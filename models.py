from db import get_connection

def get_tables():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, status FROM tables")
    tables = cursor.fetchall()
    conn.close()
    return tables

def get_menu_items():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, price FROM menu_items")
    menu = cursor.fetchall()
    conn.close()
    return menu

def create_order(table_id, items):
    """
    items: List of tuples: (menu_item_id, quantity)
    """
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("INSERT INTO orders (table_id, status, total) VALUES (?, ?, ?)", (table_id, "pending", 0))
        order_id = cursor.lastrowid
        
        total = 0
        for (menu_item_id, qty) in items:
            cursor.execute("SELECT price FROM menu_items WHERE id=?", (menu_item_id,))
            price = cursor.fetchone()[0]
            total += price * qty
            cursor.execute("INSERT INTO order_items (order_id, menu_item_id, quantity) VALUES (?, ?, ?)", (order_id, menu_item_id, qty))
        
        cursor.execute("UPDATE orders SET total=? WHERE id=?", (total, order_id))
        cursor.execute("UPDATE tables SET status=? WHERE id=?", ("occupied", table_id))
        conn.commit()
        return order_id, total

    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()

def get_order_items(order_id):
    conn = get_connection()
    c = conn.cursor()
    c.execute("""
        SELECT mi.name, oi.quantity, mi.price 
        FROM order_items oi 
        JOIN menu_items mi ON oi.menu_item_id = mi.id
        WHERE oi.order_id=?
    """, (order_id,))
    items = c.fetchall()
    conn.close()
    return items

def complete_order(order_id):
    conn = get_connection()
    c = conn.cursor()
    c.execute("UPDATE orders SET status='completed' WHERE id=?", (order_id,))
    # Find table_id for order and free it
    c.execute("SELECT table_id FROM orders WHERE id=?", (order_id,))
    table_id = c.fetchone()[0]
    if table_id:
        c.execute("UPDATE tables SET status='available' WHERE id=?", (table_id,))
    conn.commit()
    conn.close()

def get_pending_orders():
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT id, table_id, total FROM orders WHERE status='pending'")
    orders = c.fetchall()
    conn.close()
    return orders

def get_table_name(table_id):
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT name FROM tables WHERE id=?", (table_id,))
    result = c.fetchone()
    conn.close()
    return result[0] if result else "Unknown"

