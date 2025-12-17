from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
from .db_config import DB_USERNAME,DB_HOST,DB_PASSWORD,CURD_SCHEMA

DATABASE_URL:str = f"mysql+pymysql://{DB_USERNAME}:{DB_PASSWORD}@{DB_HOST}:3306/{CURD_SCHEMA}"


try:
    engine = create_engine(
        DATABASE_URL,
        pool_pre_ping=True,     # Detect dead connections
        pool_recycle=1800       # Recycle connections every 30 mins
    )
except Exception as exc:
    raise RuntimeError(f"Database engine creation failed: {exc}")

session_local:sessionmaker = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


def get_db():
    db = session_local()
    try:
        yield db
    finally:
        db.close()

