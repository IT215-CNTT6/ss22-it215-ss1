from sqlalchemy.orm import sessionmaker,declarative_base
from sqlalchemy import create_engine

DATABASE_URL = "mysql+pymysql://root:123456@localhost:3306/dev_db"

engine = create_engine(DATABASE_URL)

LocalSession = sessionmaker(bind=engine,autoflush=False,autocommit=False)

Base = declarative_base()

def get_db ():
    db = LocalSession()
    try:
        yield db 
    finally:
        db.close()