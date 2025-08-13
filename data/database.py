from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from config.settings import POSTGRESQL_URL

engine = create_engine(POSTGRESQL_URL)
SessionLocal = sessionmaker(bind=engine)
