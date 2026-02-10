from __future__ import annotations

import asyncio
import csv
from pathlib import Path

from crud_sql_alchemy_api.db.engine import engine
from crud_sql_alchemy_api.db.base import Base
from crud_sql_alchemy_api.models.car import Car
from crud_sql_alchemy_api.uow.car_uow import CarUnitOfWork


async def init_db() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    PROJECT_ROOT = Path(__file__).resolve().parents[3]
    csv_path = PROJECT_ROOT / "data" / "cars.csv"
    with csv_path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    inserted = 0

    async with CarUnitOfWork() as uow:
        for row in rows:
            car = Car(
                make=row["make"].strip(),
                model=row["model"].strip(),
                engine_type=row["engine_type"].strip(),
                year=int(row["year"]),
                color=row["color"].strip(),
                price=float(row["price"]),
            )
            await uow.cars.create_car(car)
            inserted += 1

    print(f"Inserted {inserted} rows from CSV.")


if __name__ == "__main__":
    asyncio.run(init_db())
