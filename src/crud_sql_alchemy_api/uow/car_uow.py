from __future__ import annotations

from typing import Callable

from sqlalchemy.ext.asyncio import AsyncSession

from crud_sql_alchemy_api.db.engine import async_session_factory
from crud_sql_alchemy_api.repositories.car_repository import CarRepository


class CarUnitOfWork:
    def __init__(
            self,
            session_factory: Callable[[], AsyncSession] = async_session_factory,
    ) -> None:
        self._session_factory = session_factory
        self.session: AsyncSession | None = None
        self.cars: CarRepository

    async def __aenter__(self) -> "CarUnitOfWork":
        self.session = self._session_factory()
        self.cars = CarRepository(self.session)
        return self

    async def __aexit__(self, exc_type, exc, tb) -> None:
        assert self.session is not None
        try:
            if exc_type is None:
                await self.session.commit()
            else:
                await self.session.rollback()
        finally:
            await self.session.close()
