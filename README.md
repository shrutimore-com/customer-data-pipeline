# Customer Ingestion System — Microservices Architecture

A two-service backend system built with **Flask** and **FastAPI** communicating over HTTP — demonstrating real-world microservices design, inter-service communication, PostgreSQL integration, and Docker containerization.

> This is not a single-script ETL. It is a distributed backend system with two independent services, each with its own responsibility, Dockerfile, and API surface.

---

## Architecture Overview

```
┌─────────────────────────────────────────────────────────┐
│                    Docker Network                        │
│                                                          │
│  ┌──────────────────┐        ┌──────────────────────┐   │
│  │  Main Server     │        │  Pipeline Server     │   │
│  │  (Flask)         │──────▶ │  (FastAPI)           │   │
│  │                  │  HTTP  │                      │   │
│  │  - Serves        │  call  │  - Fetches customer  │   │
│  │    customer data │        │    data from ext API │   │
│  │    to clients    │        │  - Cleans & stores   │   │
│  │  - Triggers      │        │    data in PostgreSQL│   │
│  │    pipeline runs │        │  - Exposes ingestion │   │
│  └──────────────────┘        │    endpoints         │   │
│           │                  └──────────┬───────────┘   │
│           │                             │               │
│           └─────────────┬───────────────┘               │
│                         ▼                               │
│              ┌─────────────────────┐                    │
│              │     PostgreSQL      │                    │
│              │   customer_db       │                    │
│              └─────────────────────┘                    │
└─────────────────────────────────────────────────────────┘
```

---

## Why Two Frameworks?

**Flask (Main Server)** — handles client-facing requests. Lightweight, routing-focused, ideal for a service that primarily reads and serves data.

**FastAPI (Pipeline Server)** — handles the data ingestion workload. Async-capable, auto-generates OpenAPI docs, and provides fast validation via Pydantic — the right tool for a service that processes external API responses and writes to a database.

The two services communicate via HTTP requests. This means either service can be scaled, redeployed, or replaced independently — a core principle of microservices design.

---

## Tech Stack

| Component | Technology |
|---|---|
| Main Server | Python 3.12 + Flask |
| Pipeline Server | Python 3.12 + FastAPI + Uvicorn |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Containerization | Docker + Docker Compose |
| HTTP Client | Requests |
| Config | python-dotenv |

---

## Project Structure

```
project/
│
├── main-server/
│   ├── main.py              # Flask app — client-facing API
│   ├── Dockerfile
│   ├── requirements.txt
│   └── .env                 # Main server config
│
├── pipeline-server/
│   ├── main.py              # FastAPI app — ingestion endpoints
│   ├── database.py          # SQLAlchemy engine and session
│   ├── models.py            # ORM models (Customer table)
│   ├── Dockerfile
│   ├── requirements.txt
│   └── .env                 # Pipeline server config
│
├── docker-compose.yml       # Orchestrates both services + PostgreSQL
└── README.md
```

---

## Service Responsibilities

### Main Server (Flask)
- Exposes customer data endpoints to external clients
- Communicates with Pipeline Server to trigger data ingestion
- Acts as the gateway layer — clients never talk to the pipeline directly

### Pipeline Server (FastAPI)
- Connects to external customer data API
- Fetches, validates, and cleans incoming records
- Stores processed data in PostgreSQL via SQLAlchemy ORM
- Exposes internal endpoints consumed by the Main Server

---

## Database Setup

```sql
CREATE DATABASE customer_db;
```

Connection string:
```
postgresql://postgres:postgres123@localhost:5432/customer_db
```

*(Use environment variables in production — never hardcode credentials)*

---

## How to Run

```bash
# Clone the repo
git clone https://github.com/shrutimore-com/customer-data-pipeline.git
cd customer-data-pipeline

# Configure environment variables
# Edit main-server/.env and pipeline-server/.env with your settings

# Start all services with Docker Compose
docker-compose up --build

# Services will be available at:
# Main Server (Flask):     http://localhost:5000
# Pipeline Server (FastAPI): http://localhost:8000
# FastAPI auto-docs:         http://localhost:8000/docs
```

---

## Key Engineering Concepts Demonstrated

| Concept | How it appears in this project |
|---|---|
| Microservices | Two independent services with separate codebases and Dockerfiles |
| Inter-service communication | Flask calls FastAPI over HTTP within the Docker network |
| Separation of concerns | Ingestion logic fully decoupled from serving logic |
| ORM-based DB access | SQLAlchemy models and sessions in pipeline server |
| Docker orchestration | Both services + PostgreSQL managed via Docker Compose |
| Environment-based config | All secrets loaded from `.env` files |

---

## What I Learned Building This

- How to design a system where two services have clearly separate responsibilities
- Inter-service HTTP communication inside a Docker network
- When to use Flask vs FastAPI — and why the choice matters per service
- SQLAlchemy session management in a multi-request FastAPI service
- Docker Compose networking: services can reference each other by container name
- The practical difference between a monolith and a microservice split

---

## Status

- [x] Flask main server
- [x] FastAPI pipeline server
- [x] Inter-service HTTP communication
- [x] SQLAlchemy ORM models
- [x] PostgreSQL integration
- [x] Docker + Docker Compose
- [ ] JWT authentication on main server endpoints *(planned)*
- [ ] Scheduled pipeline runs (cron / Celery) *(planned)*
- [ ] AWS deployment *(planned)*

---

## Contact

**Shruti More** — Python Backend Developer
[LinkedIn](https://www.linkedin.com/in/shruti-moreb77b57201) | [GitHub](https://github.com/shrutimore-com) | shrutimore2599@gmail.com
