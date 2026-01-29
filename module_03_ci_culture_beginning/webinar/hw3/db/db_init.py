from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from pathlib import Path

db_connection_string: str = 'sqlite:///' + str(Path(__file__).parents[0].joinpath('data', 'database.db'))

engine = create_engine(db_connection_string, echo=False)

Session = sessionmaker(bind=engine)
session = Session()