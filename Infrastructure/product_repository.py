from Infrastructure.database import get_connection


class ProductRepository:

    def create_table(self):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            quantity INTEGER NOT NULL
        )
        """)

        conn.commit()
        conn.close()

    def insert(self, name, quantity):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO products (name, quantity)
        VALUES (?, ?)
        """, (name, quantity))

        conn.commit()
        conn.close()

    def get_all(self):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM products")
        rows = cursor.fetchall()

        conn.close()
        return rows
    
    def update(self, product_id, name, quantity):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
        UPDATE products
        SET name = ?, quantity = ?
        WHERE id = ?
        """, (name, quantity, product_id))

        conn.commit()
        conn.close()
    def delete(self, product_id):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
        DELETE FROM products
        WHERE id = ?
        """, (product_id,))

        conn.commit()
        conn.close()
    def create_movement_table(self):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS stock_movements (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER,
            type TEXT,
            quantity INTEGER,
            date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        conn.commit()
        conn.close()
    def update_stock(self, product_id, quantity_change):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
        UPDATE products
        SET quantity = quantity + ?
        WHERE id = ?
        """, (quantity_change, product_id))

        conn.commit()
        conn.close()
    def add_movement(self, product_id, movement_type, quantity):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO stock_movements (product_id, type, quantity)
        VALUES (?, ?, ?)
        """, (product_id, movement_type, quantity))

        conn.commit()
        conn.close()