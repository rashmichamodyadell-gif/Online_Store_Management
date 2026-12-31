from fastapi import APIRouter
from app.schemas.product_schema import ProductCreate, ProductUpdate, ProductOut
from app.services.product_service import ProductService

router = APIRouter(prefix="/products", tags=["Products"])
service = ProductService()

@router.post("/", response_model=ProductOut, status_code=201)
def create_product(data: ProductCreate):
    return service.create(data)

@router.get("/", response_model=list[ProductOut])
def list_products():
    return service.list()

@router.get("/{item_id}", response_model=ProductOut)
def get_product(item_id: int):
    return service.get(item_id)

@router.put("/{item_id}", response_model=ProductOut)
def update_product(item_id: int, data: ProductUpdate):
    return service.update(item_id, data)

@router.delete("/{item_id}")
def delete_product(item_id: int):
    return service.delete(item_id)

@router.get("/category/{category_id}", response_model=list[ProductOut])
def products_by_category(category_id: int):
    return service.list(category_id)

