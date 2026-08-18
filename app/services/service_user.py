from sqlalchemy.orm import Session
from app.schemas.schema_user import UserCreate,UserLogin
from app.models.user import User
from fastapi import HTTPException,status
from app.cores.security import hash_password,verify_password

def create_user(db : Session, user: UserCreate):
    exist_user = db.query(User).filter(User.userName == user.userName).first()

    if exist_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="UserName has exist")
    hashed_password = hash_password(user.password)
    new_user = User(
        userName =user.userName,
        hashed_password = hashed_password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def authen_user(db: Session,user_data:UserLogin):
    user = db.query(User).filter(User.userName == user_data.userName).first()
    if not user or not verify_password(user_data.password,user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email hoặc mật khẩu không chính xác"
        )
    return user