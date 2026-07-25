import os
from dotenv import load_dotenv

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

# laoding environment variables
load_dotenv()
DB_URL = os.getenv("DATABASE_URL")
if not DB_URL :
    print('db url not found or empty : ', DB_URL)

# creating db engine 
engine = create_engine(DB_URL)

sessionLocal = sessionmaker(autoflush=False, bind=engine)

base = declarative_base()

def get_db():
    db = sessionLocal()
    try :
        yield db
    finally:
        db.close()

# createEngine function takes db url and creates a db engine. (where does this engine present? is it present locally ?)
# 
