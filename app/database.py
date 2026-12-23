from pathlib import Path

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import DeclarativeBase

DATABASE_PATH = Path(__file__).resolve().parent.parent / "blog.db"
SQLALCHEMY_DATABASE_URL = URL.create(
    "sqlite+aiosqlite",
    database=str(DATABASE_PATH),
)

engine = create_async_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
)

AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


class Base(DeclarativeBase):
    pass


async def get_db():
    async with AsyncSessionLocal() as session:
        yield session