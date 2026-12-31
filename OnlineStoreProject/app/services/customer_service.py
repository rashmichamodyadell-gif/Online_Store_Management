from fastapi import HTTPException
from psycopg.errors import UniqueViolation, ForeignKeyViolation
from app.repositories.customer_repository import CustomerRepository

class CustomerService:
    def __init__(self):
        self.repo = CustomerRepository()

    def create(self, data):
        try:
            result = self.repo.create(data)
        except UniqueViolation:
            raise HTTPException(409, "A record with this unique value already exists")
        except ForeignKeyViolation:
            raise HTTPException(400, "Referenced record does not exist")
        return result

    def list(self):
        return self.repo.list()

    def get(self, item_id):
        result = self.repo.get(item_id)
        if not result:
            raise HTTPException(404, "Customer not found")
        return result

    def update(self, item_id, data):
        try:
            result = self.repo.update(item_id, data)
        except UniqueViolation:
            raise HTTPException(409, "A record with this unique value already exists")
        except ForeignKeyViolation:
            raise HTTPException(400, "Referenced record does not exist")
        if not result:
            raise HTTPException(404, "Customer not found")
        return result

    def delete(self, item_id):
        try:
            result = self.repo.delete(item_id)
        except ForeignKeyViolation:
            raise HTTPException(409, "Cannot delete: this record is referenced by another record")
        if not result:
            raise HTTPException(404, "Customer not found")
        return {"message": "Customer deleted successfully"}
