from app.database.connection import connection

class CustomerRepository:
    def create(self, data):
        with connection() as conn:
            return conn.execute(
                """INSERT INTO customers (full_name,email,contact_number,delivery_address)
                   VALUES (%s,%s,%s,%s) RETURNING *""",
                (data.full_name, data.email, data.contact_number, data.delivery_address)
            ).fetchone()

    def list(self):
        with connection() as conn:
            return conn.execute("SELECT * FROM customers ORDER BY id").fetchall()

    def get(self, item_id):
        with connection() as conn:
            return conn.execute("SELECT * FROM customers WHERE id=%s", (item_id,)).fetchone()

    def update(self, item_id, data):
        with connection() as conn:
            return conn.execute(
                """UPDATE customers SET full_name=%s,email=%s,contact_number=%s,
                   delivery_address=%s WHERE id=%s RETURNING *""",
                (data.full_name, data.email, data.contact_number, data.delivery_address, item_id)
            ).fetchone()

    def delete(self, item_id):
        with connection() as conn:
            return conn.execute("DELETE FROM customers WHERE id=%s RETURNING id", (item_id,)).fetchone()
