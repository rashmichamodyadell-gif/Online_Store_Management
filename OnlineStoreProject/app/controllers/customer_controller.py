from fastapi import APIRouter
from app.schemas.customer_schema import CustomerCreate, CustomerUpdate, CustomerOut
from app.services.customer_service import CustomerService

router = APIRouter(prefix="/customers", tags=["Customers"])
service = CustomerService()

@router.post("/", response_model=CustomerOut, status_code=201)
def create_customer(data: CustomerCreate):
    return service.create(data)

@router.get("/", response_model=list[CustomerOut])
def list_customers():
    return service.list()

@router.get("/{item_id}", response_model=CustomerOut)
def get_customer(item_id: int):
    return service.get(item_id)

@router.put("/{item_id}", response_model=CustomerOut)
def update_customer(item_id: int, data: CustomerUpdate):
    return service.update(item_id, data)

@router.delete("/{item_id}")
def delete_customer(item_id: int):
    return service.delete(item_id)

