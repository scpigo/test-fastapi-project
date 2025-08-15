from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

database_url = os.getenv("MYSQL_URL", "mysql+pymysql://fastapi_user:fastapi_password@db/fastapi_test")
engine = create_engine(database_url)
session_local = sessionmaker(autocommit=False, autoflush=False, bind=engine)
base = declarative_base()