# Online Store Management System

Backend REST API built with Python, FastAPI, PostgreSQL, Psycopg and **raw parameterized SQL**. No ORM is used.

## Features
- CRUD for categories, products and customers.
- Product filtering by category (`GET /products/category/{category_id}`).
- Create orders with one or more products; totals are calculated by the server.
- Row locking (`FOR UPDATE`) and a database transaction protect stock during order creation.
- Cancel eligible orders and restore stock.
- Pydantic request/response validation and HTTP error responses.

## Project structure
```text
online_store/
├── app/
│   ├── controllers/   # HTTP routes
│   ├── services/      # business rules
│   ├── repositories/  # parameterized raw SQL
│   ├── schemas/       # Pydantic DTOs
│   ├── models/        # lightweight dataclasses (not ORM)
│   ├── database/      # PostgreSQL connection
│   └── main.py
├── sql/schema.sql
├── .env.example
├── requirements.txt
└── README.md
```

## Setup (Windows PowerShell)
1. Install Python 3.10+ and PostgreSQL.
2. Create the database:
3. Install packages:
   ```powershell
   pip install -r requirements.txt
   ```
4. Start the API from the project root:
   ```powershell
   uvicorn app.main:app --reload
   ```
5. Open Swagger UI: http://127.0.0.1:8000/docs


## Order rules
- Customer and products must exist.
- At least one item is required.
- Quantity must be positive and cannot exceed stock.
- The server calculates item subtotals and order total using current database prices.
- Order creation and stock reduction are committed together; errors roll back the transaction.
- Orders in Shipped or Delivered status cannot be cancelled. Cancellation restores stock once.

## Notes
- All SQL statements are parameterized.
- Category/customer/product delete operations may return HTTP 409 when related records prevent deletion.
- Use Postman or Swagger UI to test success cases, invalid IDs, duplicate customer emails, insufficient stock, status changes and stock restoration.
- This is an educational starter implementation. Review and understand each layer before submission, and add automated tests/screenshots for your own demonstration.
