from fastapi import HTTPException
from app.repositories.order_repository import OrderRepository

class OrderService:
    def __init__(self):
        self.repo = OrderRepository()

    def create(self, data):
        try:
            return self.repo.create(data)
        except ValueError as exc:
            raise HTTPException(400, str(exc))

    def list(self):
        return self.repo.list()

    def get(self, order_id):
        result = self.repo.get(order_id)
        if not result:
            raise HTTPException(404, "Order not found")
        return result

    def by_customer(self, customer_id):
        result = self.repo.by_customer(customer_id)
        return result

    def update_status(self, order_id, status):
        result = self.repo.update_status(order_id, status)
        if not result:
            raise HTTPException(404, "Order not found, or cancelled orders cannot be updated")
        return result

    def cancel(self, order_id):
        try:
            result = self.repo.cancel(order_id)
        except ValueError as exc:
            raise HTTPException(400, str(exc))
        if not result:
            raise HTTPException(404, "Order not found")
        return result
