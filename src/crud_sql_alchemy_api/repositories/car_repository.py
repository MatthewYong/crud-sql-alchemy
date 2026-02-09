from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from crud_sql_alchemy_api.models.car import Car


class CarRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def list_all(self) -> list[Car]:
        result = await self.session.execute(select(Car).order_by(Car.id))
        return list(result.scalars().all())

    async def get_by_id(self, car_id: int) -> Car | None:
        return await self.session.get(Car, car_id)

    async def add(self, car: Car) -> Car:
        self.session.add(car)
        await self.session.flush()
        return car
