from sqlalchemy.ext.asyncio import create_async_engine,async_sessionmaker
from sqlalchemy.orm import AsyncSession
from .models import Base

class Database:
   '''Manages database connections and operations using SQLAlchemy async.
    
   Attributes:
      engine: SQLAlchemy async engine instance
      asyncSession: Session factory for creating database sessions
    
   Args:
      db_url: Database connection URL
        
   Example:
      >>> db = Database("sqlite+aiosqlite:///./test.db")
      >>> await db.create_all_tables()
   '''
   def __init__(self, db_url: str):
      self.engine = create_async_engine(db_url)
      self.asyncSession = async_sessionmaker(self.engine)
   
   def get_session(self) -> AsyncSession:
      return self.asyncSession()
   
   async def create_all_tables(self):
      async with self.engine.begin() as conn:
         await conn.run_sync(Base.metadata.create_all)
