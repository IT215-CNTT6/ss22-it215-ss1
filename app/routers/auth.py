from fastapi import APIRouter,status,Depends
from app.schemas.schema_user import UserCreate,UserResponse,UserLogin
from sqlalchemy.orm import Session
from app.db.database import get_db
import app.services.service_user as user_service
from app.cores.security import create_access_token


router = APIRouter(
    prefix="/api",
    tags=["Authentntication"]
)

@router.post("/register",status_code=status.HTTP_201_CREATED,response_model=UserResponse)
def register_user(user: UserCreate,db: Session = Depends(get_db)):
    data = user_service.create_user(db,user)
    return data

@router.post("/login",status_code=status.HTTP_200_OK)
def login_user(user: UserLogin,db: Session= Depends(get_db)):
    users = user_service.authen_user(db,user)
    access_token = create_access_token(data= {"sub": users.userName,"id": users.id})
    return {
        "message": "Đăng nhập thành công",
        "access_token": access_token,
        "token_type": "bearer",
        "data": {
            "id": users.id,
            "name": users.userName,
        }
    }
