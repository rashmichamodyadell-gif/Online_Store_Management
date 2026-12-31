from app.database.connection import connection

class ProductRepository:
    def create(self, data):
        with connection() as conn:
            return conn.execute(
                """INSERT INTO products (name, description, price, stock_quantity, category_id)
                   VALUES (%s,%s,%s,%s,%s) RETURNING *""",
                (data.name, data.description, data.price, data.stock_quantity, data.category_id)
            ).fetchone()

    def list(self, category_id=None):
        with connection() as conn:
            if category_id is not None:
                return conn.execute("SELECT * FROM products WHERE category_id=%s ORDER BY id", (category_id,)).fetchall()
            return conn.execute("SELECT * FROM products ORDER BY id").fetchall()

    def get(self, item_id):
        with connection() as conn:
            return conn.execute("SELECT * FROM products WHERE id=%s", (item_id,)).fetchone()

    def update(self, item_id, data):
        with connection() as conn:
            return conn.execute(
                """UPDATE products SET name=%s, description=%s, price=%s,
                   stock_quantity=%s, category_id=%s WHERE id=%s RETURNING *""",
                (data.name, data.description, data.price, data.stock_quantity, data.category_id, item_id)
            ).fetchone()

    def delete(self, item_id):
        with connection() as conn:
            return conn.execute("DELETE FROM products WHERE id=%s RETURNING id", (item_id,)).fetchone()
