from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base
from config import get_settings

settings = get_settings()

# Configure connection args based on database type
connect_args = {}
if "neon.tech" in settings.DATABASE_URL or "postgresql" in settings.DATABASE_URL:
    # Neon PostgreSQL requires SSL and specific server settings
    connect_args = {
        "ssl": "require",
        "server_settings": {
            "jit": "off"
        }
    }
elif "sqlite" in settings.DATABASE_URL:
    connect_args = {"check_same_thread": False}

engine = create_async_engine(
    settings.DATABASE_URL, 
    echo=False,
    connect_args=connect_args
)
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

Base = declarative_base()

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
