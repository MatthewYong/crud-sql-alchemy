import pytest

from crud_sql_alchemy_api.models.car import Car
from crud_sql_alchemy_api.repositories.car_repository import CarRepository


@pytest.mark.asyncio
async def test_create_car_and_get_by_id(session):
    repo = CarRepository(session)

    car = Car(
        make="Toyota",
        model="Corolla",
        year=2020,
        color="White",
        price=21000.0,
    )

    created = await repo.create_car(car)

    assert created.id is not None

    fetched = await repo.get_car_by_id(created.id)

    assert fetched is not None
    assert fetched.id == created.id
    assert fetched.make == "Toyota"
    assert fetched.model == "Corolla"
    assert fetched.year == 2020
    assert fetched.color == "White"
    assert fetched.price == 21000.0


@pytest.mark.asyncio
async def test_list_cars(session):
    repo = CarRepository(session)

    await repo.create_car(Car(make="Toyota", model="Corolla", year=2020, color="White", price=21000.0))
    await repo.create_car(Car(make="Honda", model="Civic", year=2019, color="Black", price=19000.0))

    await session.flush()

    cars = await repo.list_cars()
    assert len(cars) == 2
    assert  cars[0].make == "Toyota"
    assert  cars[0].model == "Corolla"
    assert  cars[0].year == 2020
    assert  cars[0].color == "White"
    assert  cars[0].price == 21000.0

    assert  cars[1].make == "Honda"
    assert  cars[1].model == "Civic"
    assert  cars[1].year == 2019
    assert  cars[1].color == "Black"
    assert  cars[1].price == 19000.0


@pytest.mark.asyncio
async def test_get_car_by_id(session):
    repo = CarRepository(session)

    await repo.create_car(Car(id=0, make="Toyota", model="Corolla", year=2020, color="White", price=21000.0))
    await repo.create_car(Car(id=1, make="Honda", model="Civic", year=2019, color="Black", price=19000.0))

    await session.flush()

    car = await repo.get_car_by_id(1)

    assert  car.make == "Honda"
    assert  car.model == "Civic"
    assert  car.year == 2019
    assert  car.color == "Black"
    assert  car.price == 19000.0


@pytest.mark.asyncio
async def test_get_car_by_id(session):
    repo = CarRepository(session)

    await repo.create_car(Car(id=0, make="Toyota", model="Corolla", year=2020, color="White", price=21000.0))
    await repo.create_car(Car(id=1, make="Honda", model="Civic", year=2019, color="Black", price=19000.0))

    await session.flush()

    car = await repo.get_car_by_id(1)

    assert  car.make == "Honda"
    assert  car.model == "Civic"
    assert  car.year == 2019
    assert  car.color == "Black"
    assert  car.price == 19000.0


@pytest.mark.asyncio
async def test_update_car(session):
    repo = CarRepository(session)

    toyota = Car(make="Toyota", model="Corolla", year=2020, color="White", price=21000.0)
    honda  = Car(make="Honda", model="Civic", year=2019, color="Black", price=19000.0)

    created_toyota = await repo.create_car(toyota)
    await repo.create_car(honda)

    await session.flush()

    new_data = Car(
        make="Toyota",
        model="Corolla",
        year=2021,
        color="Blue",
        price=22000.0,
    )

    updated = await repo.update_car(created_toyota.id, new_data)

    assert updated is not None
    assert updated.make == "Toyota"
    assert updated.model == "Corolla"
    assert updated.year == 2021
    assert updated.color == "Blue"
    assert updated.price == 22000.0


@pytest.mark.asyncio
async def test_delete_car(session):
    repo = CarRepository(session)

    await repo.create_car(Car(id=0, make="Toyota", model="Corolla", year=2020, color="White", price=21000.0))
    await repo.create_car(Car(id=1, make="Honda", model="Civic", year=2019, color="Black", price=19000.0))

    await session.flush()

    await repo.delete_car(1)
    cars = await repo.list_cars()

    assert len(cars) == 1


