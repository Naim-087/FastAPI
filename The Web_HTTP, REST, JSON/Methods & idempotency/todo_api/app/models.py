# Create the database model
# Create app/models.py.

# Purpose: Define how a task will be stored in our SQLite database.

from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Boolean
)

from .database import Base


from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Boolean
)

# Understand the code:

# - Base: Connects this class to SQLAlchemy's ORM system.
# - __tablename__: Specifies the SQLite table name.
# - primary_key=True: Makes id the unique primary key.
# - nullable=False: Requires a value.
# - default=False: New tasks are incomplete by default.
# - default="medium": Default task priority is medium.