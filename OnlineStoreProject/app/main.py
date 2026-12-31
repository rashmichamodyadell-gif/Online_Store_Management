from fastapi import FastAPI

from app.controllers.product_controller import router as product_router
from app.controllers.category_controller import router as category_router
from app.controllers.customer_controller import router as customer_router
from app.controllers.order_controller import router as order_router

app = FastAPI(
    title="Online Store",
    contact={
        "name":"Rashmi Chamodya",
        "email":"rushydesigns@gmail.com",
        "Contact":"+94123694578"
    }
)

app.include_router(product_router)
app.include_router(category_router)
app.include_router(customer_router)
app.include_router(order_router)


@app.get("/")
def root():
    return {"message": "Online Store API is running"}