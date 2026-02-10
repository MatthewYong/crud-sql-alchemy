# Crud Sql Alchemy API

This project is a reference template demonstrating how to structure a modern, 
database-centric Python application using:

- Python 3.13+
- MySQL with an async driver (asyncmy)
- SQLAlchemy
- Repository pattern
- Unit-of-Work pattern (transaction + session lifecycle managed consistently)
- CSV initial data load from data/cars.csv
- pytest-asyncio for async integration-style repository tests

This project is intended as an **introductory Python upskilling task**.

---

## Requirements

- Python **3.13+**
- pip
- Virtual environment support

---

## Setup

### 1. Create and activate a virtual environment

**Windows**

- python -m venv .venv
  .venv\Scripts\activate

**macOS/Linux**

- python3 -m venv .venv
  source .venv/bin/activate

---

### 2. Install dependencies

- pip install -r requirements.txt

---

### 3. Run database via Docker 

Use: 
```javascript
docker-compose up -d  
```
to run the database.

Verify the container is up:
```javascript
docker ps
```

---

### 4. Initialize Database + Load CSV Data

Run from the project root:
```javascript
python -m crud_sql_alchemy_api.db.init_db  
```

Expected output (example):
```javascript
Inserted 12 rows from CSV. 
```

---

## Demo: CRUD Operations (End-to-End)

This script demonstrates:
- Create
- Fetch by id
- Update
- List
- Delete
- Verify delete

Run from the project root:
```javascript
python -m crud_sql_alchemy_api.scripts.demo_crud
```
You should see logs like:

```javascript
[CREATE] Car created with id=1
[FETCH] id=1, make=Toyota, model=Corolla-20260210-123456, year=2020
[UPDATE] year=2021, color=Blue, price=22000.0
[LIST] Total cars in DB: 12
[DELETE] Deleted car id=1: True
[VERIFY] Cars remaining after delete: 11
```

---

## How To Test

Tests must run against an isolated database.

Your test setup:
- Creates schema once per session (Base.metadata.create_all)
- Cleans data between tests (delete(Car))

### Run tests
```javascript
pytest -q
```


