from __future__ import annotations

import asyncio
from datetime import datetime

from crud_sql_alchemy_api.models.car import Car
from crud_sql_alchemy_api.uow.car_uow import CarUnitOfWork


async def main() -> None:
    run_id = datetime.now().strftime("%Y%m%d-%H%M%S")

    async with CarUnitOfWork() as uow:
        car = Car(
            make="Toyota",
            model=f"Corolla-{run_id}",
            engine_type="Diesel",
            year=2020,
            color="White",
            price=21000.0,
        )
        await uow.cars.create_car(car)
        car_id = car.id
        print(f"[CREATE] Car created with id={car_id}")

    async with CarUnitOfWork() as uow:
        car = await uow.cars.get_car_by_id(car_id)
        print(f"[FETCH] id={car.id}, make={car.make}, model={car.model}, year={car.year}")

    async with CarUnitOfWork() as uow:
        updated = await uow.cars.update_car(
            car_id,
            year=2021,
            color="Blue",
            price=22000.0,
        )
        print(f"[UPDATE] year={updated.year}, color={updated.color}, price={updated.price}")

    async with CarUnitOfWork() as uow:
        cars = await uow.cars.list_cars()
        print(f"[LIST] Total cars in DB: {len(cars)}")

    async with CarUnitOfWork() as uow:
        deleted = await uow.cars.delete_car(car_id)
        print(f"[DELETE] Deleted car id={car_id}: {deleted}")

    async with CarUnitOfWork() as uow:
        cars = await uow.cars.list_cars()
        print(f"[VERIFY] Cars remaining after delete: {len(cars)}")


if __name__ == "__main__":
    asyncio.run(main())
