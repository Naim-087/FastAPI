# Understand these important concepts:
# - create_engine() creates the database engine.
# - SessionLocal creates database sessions.
# - Base is the parent class for our database models.
# - get_db() provides a database session to an API request and closes it afterward.
# Our database file will be created as todo.db in the project root.


from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

#SQlite database Location

DATABASE_URL = "sqlite:///./todo.db"

#create engine

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread" : False}
)


SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

# Base class for database models
class Base(DeclarativeBase):
    pass

#Database dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



