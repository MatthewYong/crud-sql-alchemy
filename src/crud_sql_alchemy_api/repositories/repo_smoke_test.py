import asyncio
from datetime import datetime

from crud_sql_alchemy_api.models.car import Car
from crud_sql_alchemy_api.uow.car_uow import CarUnitOfWork


async def main() -> None:
    run_id = datetime.now().strftime("%Y%m%d-%H%M%S")
    new_car = Car(make="BMW", model=f"X3-{run_id}", year=2022, color="Blue", price=42000.0)

    async with CarUnitOfWork() as uow:
        await uow.cars.add(new_car)
        print("Inserted car id:", new_car.id)

    async with CarUnitOfWork() as uow:
        cars = await uow.cars.list_all()
        print("Cars in DB:", len(cars))
        last = cars[-1]
        print("Last car:", last.id, last.make, last.model, last.year)


if __name__ == "__main__":
    asyncio.run(main())
