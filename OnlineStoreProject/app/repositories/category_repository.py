from app.database.connection import connection

class CategoryRepository:
    def create(self, data):
        with connection() as conn:
            return conn.execute(
                "INSERT INTO categories (name, description) VALUES (%s, %s) RETURNING *",
                (data.name, data.description)
            ).fetchone()

    def list(self):
        with connection() as conn:
            return conn.execute("SELECT * FROM categories ORDER BY id").fetchall()

    def get(self, item_id):
        with connection() as conn:
            return conn.execute("SELECT * FROM categories WHERE id=%s", (item_id,)).fetchone()

    def update(self, item_id, data):
        with connection() as conn:
            return conn.execute(
                "UPDATE categories SET name=%s, description=%s WHERE id=%s RETURNING *",
                (data.name, data.description, item_id)
            ).fetchone()

    def delete(self, item_id):
        with connection() as conn:
            cur = conn.execute("DELETE FROM categories WHERE id=%s RETURNING id", (item_id,))
            return cur.fetchone()
