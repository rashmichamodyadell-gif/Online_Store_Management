from fastapi import APIRouter
from app.schemas.order_schema import OrderCreate, OrderOut, OrderStatusUpdate
from app.services.order_service import OrderService

router = APIRouter(prefix="/orders", tags=["Orders"])
service = OrderService()

@router.post("/", response_model=OrderOut, status_code=201)
def create_order(data: OrderCreate):
    return service.create(data)

@router.get("/", response_model=list[OrderOut])
def list_orders():
    return service.list()

@router.get("/customer/{customer_id}", response_model=list[OrderOut])
def customer_orders(customer_id: int):
    return service.by_customer(customer_id)

@router.get("/{order_id}", response_model=OrderOut)
def get_order(order_id: int):
    return service.get(order_id)

@router.patch("/{order_id}/status")
def update_order_status(order_id: int, data: OrderStatusUpdate):
    return service.update_status(order_id, data.status.value)

@router.patch("/{order_id}/cancel")
def cancel_order(order_id: int):
    return service.cancel(order_id)
