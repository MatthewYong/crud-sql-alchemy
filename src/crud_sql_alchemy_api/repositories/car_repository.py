from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from crud_sql_alchemy_api.models.car import Car


class CarRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def list_cars(self) -> list[Car]:
        result = await self.session.execute(select(Car).order_by(Car.id))
        return list(result.scalars().all())

    async def get_car_by_id(self, car_id: int) -> Car | None:
        return await self.session.get(Car, car_id)

    async def create_car(self, car: Car) -> Car:
        self.session.add(car)
        await self.session.flush()
        return car

    async def update_car(self, car_id: int, **fields) -> Car | None:
        car = await self.session.get(Car, car_id)
        if car is None:
            return None

        allowed = {"make", "model", "engine_type", "year", "color", "price"}
        for key, value in fields.items():

            if key not in allowed:
                raise ValueError(f"Unknown/unsupported field for update_car: {key}")
            setattr(car, key, value)

        await self.session.flush()
        return car


    async def delete_car(self, car_id: int) -> bool:
        car = await self.session.get(Car, car_id)
        if car is None:
            return False

        await self.session.delete(car)
        await self.session.flush()
        return True