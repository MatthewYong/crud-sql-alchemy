from __future__ import annotations

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

DATABASE_URL = "mysql+asyncmy://admin:changeme@localhost:3306/crud_sql_mysql"

engine = create_async_engine(DATABASE_URL, echo=True)

async_session_factory: async_sessionmaker[AsyncSession] = async_sessionmaker(
    bind=engine,
    expire_on_commit=False,
)

SessionFactory = async_session_factory
