from __future__ import annotations

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from crud_sql_alchemy_api.db.config import DATABASE_URL_ASYNC

engine = create_async_engine(DATABASE_URL_ASYNC, echo=True)

async_session_factory: async_sessionmaker[AsyncSession] = async_sessionmaker(
    bind=engine,
    expire_on_commit=False,
)
