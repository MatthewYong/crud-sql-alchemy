import asyncio
from sqlalchemy import select

from crud_sql_alchemy_api.models.car import Car
from crud_sql_alchemy_api.uow.car_uow import CarUnitOfWork


async def main() -> None:
    async with CarUnitOfWork() as uow:
        assert uow.session is not None
        result = await uow.session.execute(select(Car).order_by(Car.id))
        cars = result.scalars().all()
        print("Cars in DB:", len(cars))
        for c in cars:
            print(c.id, c.make, c.model, c.year)


if __name__ == "__main__":
    asyncio.run(main())
