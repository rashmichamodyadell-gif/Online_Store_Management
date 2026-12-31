from fastapi import APIRouter
from app.schemas.category_schema import CategoryCreate, CategoryUpdate, CategoryOut
from app.services.category_service import CategoryService

router = APIRouter(prefix="/categories", tags=["Categories"])
service = CategoryService()

@router.post("/", response_model=CategoryOut, status_code=201)
def create_category(data: CategoryCreate):
    return service.create(data)

@router.get("/", response_model=list[CategoryOut])
def list_categorys():
    return service.list()

@router.get("/{item_id}", response_model=CategoryOut)
def get_category(item_id: int):
    return service.get(item_id)

@router.put("/{item_id}", response_model=CategoryOut)
def update_category(item_id: int, data: CategoryUpdate):
    return service.update(item_id, data)

@router.delete("/{item_id}")
def delete_category(item_id: int):
    return service.delete(item_id)

