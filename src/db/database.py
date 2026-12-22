from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = (
    "postgresql+psycopg://eniolaadewale:Omoro26#@localhost:5432/expense_tracker"
)

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# 1. Engine — manages connections to PostgreSQL.
# 2. SessionLocal — creates database sessions.
# 3. get_db() — provides a session to an endpoint and closes it afterward.
# manages connections and sessions
