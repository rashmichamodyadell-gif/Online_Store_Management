from dataclasses import dataclass
from decimal import Decimal
@dataclass
class Product:
    id: int
    name: str
    price: Decimal
    stock_quantity: int
    category_id: int
