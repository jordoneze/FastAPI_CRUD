import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

load_dotenv()

connection_string = os.getenv("DATABASE_URL")

engine =create_engine(connection_string) #, echo=True)

localSession = sessionmaker(autocommit=False, autoflush=False, bind=engine) 

Base = declarative_base()