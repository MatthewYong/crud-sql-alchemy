from typing import Any, AsyncGenerator

import pytest

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql.expression import delete

from crud_sql_alchemy_api.db.engine import async_session_factory
from crud_sql_alchemy_api.models.car import Car


@pytest.fixture
async def session() -> AsyncGenerator[AsyncSession, Any]:
    async with async_session_factory() as session:
        await session.execute(delete(Car))
        await session.commit()
        yield session
        await session.rollback()