from dataclasses import dataclass
from decimal import Decimal
@dataclass
class Order:
    id: int
    customer_id: int
    total_amount: Decimal
    status: str
