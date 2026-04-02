from fastapi import FastAPI, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from models.customer import Customer
from database import Base
import requests
from datetime import datetime

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.post("/api/ingest")
def ingest_customers():
    db: Session = SessionLocal()
    page = 1
    total_processed = 0

    while True:
        response = requests.get(
            f"http://mock-server:5000/api/customers?page={page}&limit=5"
        )

        data = response.json()["data"]

        if not data:
            break

        for item in data:
            existing = db.query(Customer).filter(
                Customer.customer_id == str(item["customer_id"])
            ).first()

            if existing:
                existing.first_name = item["first_name"]
                existing.last_name = item["last_name"]
                existing.email = item["email"]
                existing.phone = item["phone"]
                existing.address = item["address"]
                existing.date_of_birth = item["date_of_birth"]
                existing.account_balance = item["account_balance"]
                existing.created_at = datetime.fromisoformat(item["created_at"])
            else:
                customer = Customer(
                    customer_id=str(item["customer_id"]),
                    first_name=item["first_name"],
                    last_name=item["last_name"],
                    email=item["email"],
                    phone=item["phone"],
                    address=item["address"],
                    date_of_birth=item["date_of_birth"],
                    account_balance=item["account_balance"],
                    created_at=datetime.fromisoformat(item["created_at"])
                )
                db.add(customer)

            total_processed += 1

        db.commit()
        page += 1

    db.close()

    return {
        "status": "success",
        "records_processed": total_processed
    }

@app.get("/api/customers")
def get_customers(page: int = 1, limit: int = 5):
    db = SessionLocal()

    start = (page - 1) * limit

    customers = db.query(Customer).offset(start).limit(limit).all()

    result = []
    for c in customers:
        result.append({
            "customer_id": c.customer_id,
            "first_name": c.first_name,
            "last_name": c.last_name,
            "email": c.email
        })

    db.close()
    return result

@app.get("/api/customers/{customer_id}")
def get_customer(customer_id: str):
    db = SessionLocal()

    customer = db.query(Customer).filter(
        Customer.customer_id == customer_id
    ).first()

    db.close()

    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    return {
        "customer_id": customer.customer_id,
        "first_name": customer.first_name,
        "last_name": customer.last_name,
        "email": customer.email,
        "phone": customer.phone
    }
