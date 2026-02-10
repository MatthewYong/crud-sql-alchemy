from __future__ import annotations

from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

from crud_sql_alchemy_api.db.config import DATABASE_URL

engine = create_async_engine(DATABASE_URL, echo=True)
SessionFactory = async_sessionmaker(engine, expire_on_commit=False)

async def get_session():
    async with SessionFactory() as session:
        yield session
