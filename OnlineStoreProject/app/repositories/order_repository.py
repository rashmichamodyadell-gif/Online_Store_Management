from app.database.connection import connection

class OrderRepository:
    def create(self, payload):
        # One transaction covers order, item inserts, and stock reduction.
        with connection() as conn:
            customer = conn.execute("SELECT id FROM customers WHERE id=%s", (payload.customer_id,)).fetchone()
            if not customer:
                raise ValueError("Customer not found")

            order = conn.execute(
                "INSERT INTO orders (customer_id) VALUES (%s) RETURNING *",
                (payload.customer_id,)
            ).fetchone()
            total = 0

            for item in payload.items:
                product = conn.execute(
                    "SELECT * FROM products WHERE id=%s FOR UPDATE", (item.product_id,)
                ).fetchone()
                if not product:
                    raise ValueError(f"Product {item.product_id} not found")
                if product["stock_quantity"] < item.quantity:
                    raise ValueError(f"Insufficient stock for product {item.product_id}")
                subtotal = product["price"] * item.quantity
                total += subtotal
                conn.execute(
                    "UPDATE products SET stock_quantity=stock_quantity-%s WHERE id=%s",
                    (item.quantity, item.product_id)
                )
                conn.execute(
                    """INSERT INTO order_items (order_id,product_id,quantity,unit_price,subtotal)
                       VALUES (%s,%s,%s,%s,%s)""",
                    (order["id"], item.product_id, item.quantity, product["price"], subtotal)
                )
            conn.execute("UPDATE orders SET total_amount=%s WHERE id=%s", (total, order["id"]))
            return self.get_with_connection(conn, order["id"])

    def get_with_connection(self, conn, order_id):
        order = conn.execute("SELECT * FROM orders WHERE id=%s", (order_id,)).fetchone()
        order["items"] = conn.execute(
            "SELECT id,product_id,quantity,unit_price,subtotal FROM order_items WHERE order_id=%s ORDER BY id",
            (order_id,)
        ).fetchall()
        return order

    def list(self):
        with connection() as conn:
            orders = conn.execute("SELECT * FROM orders ORDER BY id DESC").fetchall()
            for order in orders:
                order["items"] = conn.execute(
                    "SELECT id,product_id,quantity,unit_price,subtotal FROM order_items WHERE order_id=%s",
                    (order["id"],)
                ).fetchall()
            return orders

    def get(self, order_id):
        with connection() as conn:
            order = self.get_with_connection(conn, order_id)
            return order

    def by_customer(self, customer_id):
        with connection() as conn:
            orders = conn.execute("SELECT * FROM orders WHERE customer_id=%s ORDER BY id DESC", (customer_id,)).fetchall()
            for order in orders:
                order["items"] = conn.execute(
                    "SELECT id,product_id,quantity,unit_price,subtotal FROM order_items WHERE order_id=%s",
                    (order["id"],)
                ).fetchall()
            return orders

    def update_status(self, order_id, status):
        with connection() as conn:
            return conn.execute(
                "UPDATE orders SET status=%s WHERE id=%s AND status <> 'Cancelled' RETURNING *",
                (status, order_id)
            ).fetchone()

    def cancel(self, order_id):
        with connection() as conn:
            order = conn.execute("SELECT * FROM orders WHERE id=%s FOR UPDATE", (order_id,)).fetchone()
            if not order:
                return None
            if order["status"] == "Cancelled":
                raise ValueError("Order is already cancelled")
            if order["status"] in ("Shipped", "Delivered"):
                raise ValueError("Shipped or delivered orders cannot be cancelled")
            items = conn.execute("SELECT product_id,quantity FROM order_items WHERE order_id=%s", (order_id,)).fetchall()
            for item in items:
                conn.execute(
                    "UPDATE products SET stock_quantity=stock_quantity+%s WHERE id=%s",
                    (item["quantity"], item["product_id"])
                )
            return conn.execute(
                "UPDATE orders SET status='Cancelled' WHERE id=%s RETURNING *", (order_id,)
            ).fetchone()
