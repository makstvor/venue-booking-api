import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

load_dotenv()
url = os.getenv("DATABASE_URL")
if url is None:
    raise RuntimeError("DATABASE_URL is not set")

engine = create_engine(url)

SessionLocal = sessionmaker(bind=engine)

class Base(DeclarativeBase):
    pass
