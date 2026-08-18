from app.db.database import Base
from sqlalchemy import Column,String,Integer

class User(Base):
    __tablename__ ="User"

    id = Column(Integer,autoincrement=True,primary_key=True,index=True)
    userName = Column(String(255),nullable=False,unique=True)
    hashed_password = Column(String(100),nullable=False)