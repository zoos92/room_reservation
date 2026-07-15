from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import declarative_base, declared_attr, sessionmaker
from sqlalchemy import Column, String, Integer
from app.core.config import settings

class PreBase:
    
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower() # type: ignore
    
    id = Column(Integer, primary_key=True)

Base = declarative_base(cls=PreBase)

engine = create_async_engine(settings.database_url)
# async_session = AsyncSession(engine)
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession) # type: ignore

async def get_async_session():
    async with AsyncSessionLocal() as async_session: # type: ignore
        yield async_session