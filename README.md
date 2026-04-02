# Customer Ingestion Project

This project contains two FastAPI services:

1. Main Server
2. Pipeline Server

The Pipeline Server fetches customer data from an external API and stores it in PostgreSQL.
The Main Server communicates with the pipeline service and provides access to customer data.

---

# Tech Stack

- Python 3.12
- FastAPI
- PostgreSQL
- SQLAlchemy
- Docker
- Uvicorn
- Requests
- python-dotenv

---

# Project Structure

project/
│
├── main-server/
│   ├── main.py
│   ├── Dockerfile
│   ├── requirements.txt
│   └── .env
│
├── pipeline-server/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── Dockerfile
│   ├── requirements.txt
│   └── .env
│
└── README.md

---

# PostgreSQL Setup

Create PostgreSQL database:

```sql
CREATE DATABASE customer_db;
Database connection used: postgresql://postgres:postgres123@localhost:5432/customer_db