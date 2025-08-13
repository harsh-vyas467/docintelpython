from sqlalchemy import Column, Integer, String, Text, create_engine
from sqlalchemy.ext.declarative import declarative_base
from config.settings import POSTGRESQL_URL  # import your DB URL from settings.py

Base = declarative_base()

engine = create_engine(POSTGRESQL_URL)  # create SQLAlchemy engine here

class Entity(Base):
    __tablename__ = "entities"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255))
    type = Column(String(100))
    value_original = Column(Text)
    value_translated = Column(Text, nullable=True)
