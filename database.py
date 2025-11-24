from sqlmodel import SQLModel
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.orm import sessionmaker
from typing import AsyncGenerator
import os

POSTGRESQL_PASSWORD = os.getenv("POSTGRESQL_PASSWORD", "12345")

DATABASE_URL = f"postgresql+asyncpg://postgres:{POSTGRESQL_PASSWORD}@localhost:5432/todo_db"

engine = create_async_engine(DATABASE_URL,echo=True , future =True)

AsyncSessionLocal = sessionmaker(bind=engine,class_=AsyncSession,expire_on_commit=False)

async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        yield session