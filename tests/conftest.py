from __future__ import annotations

from typing import Any, AsyncGenerator

import pytest
from sqlalchemy import delete
from sqlalchemy.ext.asyncio import AsyncSession

from crud_sql_alchemy_api.db.base import Base
from crud_sql_alchemy_api.models.car import Car
from crud_sql_alchemy_api.db.test_engine import test_engine, test_session_factory


@pytest.fixture(scope="session", autouse=True)
async def _create_schema() -> None:
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


@pytest.fixture
async def session() -> AsyncGenerator[AsyncSession, Any]:
    async with test_session_factory() as session:
        await session.execute(delete(Car))
        await session.commit()
        yield session
        await session.rollback()
