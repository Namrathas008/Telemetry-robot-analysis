import psycopg2
from sqlalchemy import create_engine, Table, Column, Integer, String, MetaData
from sqlalchemy.ext.automap import automap_base
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,Session

def get_postgres_connection():
    """Creates and returns a SQLAlchemy Engine."""
    # Format: 'postgresql+psycopg2://user:password@host:port/database'
    DATABASE_URL = "postgresql+psycopg2://postgres:Krishna123@localhost:5432/postgres"
    engine = create_engine(DATABASE_URL)
    return engine

SyncSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=get_postgres_connection()
)

# Dependency for FastAPI (uses synchronous Session)
def get_db():
    session = SyncSessionLocal()
    try:
        yield session
    finally:
        session.close()

