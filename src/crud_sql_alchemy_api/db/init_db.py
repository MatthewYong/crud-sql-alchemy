import asyncio
import csv
from pathlib import Path

from sqlalchemy.dialects.mysql import insert as mysql_insert

from crud_sql_alchemy_api.db.engine import engine, SessionFactory
from crud_sql_alchemy_api.db.base import Base
from crud_sql_alchemy_api.models.car import Car


async def init_db() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    csv_path = Path("data/cars.csv")
    with csv_path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        cars = [
            {
                "make": row["make"].strip(),
                "model": row["model"].strip(),
                "year": int(row["year"]),
                "color": row["color"].strip(),
                "price": float(row["price"]),
            }
            for row in reader
        ]

    async with SessionFactory() as session:
        stmt = mysql_insert(Car.__table__).values(cars).prefix_with("IGNORE")
        await session.execute(stmt)
        await session.commit()

    print(f"Processed {len(cars)} rows (duplicates ignored).")


if __name__ == "__main__":
    asyncio.run(init_db())
