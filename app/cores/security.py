import bcrypt
import jwt
from datetime import datetime, timedelta, timezone

SECRET_KEY = "your-super-secret-key-for-jwt-do-not-share" # Khóa bí mật dùng để ký token
ALGORITHM = "HS256" # Thuật toán mã hóa
ACCESS_TOKEN_EXPIRE_MINUTES = 60 # Thời gian sống của token (ví dụ: 60 phút)

def hash_password(password:str,cost_factor : int = 12)-> str:
    password_byte = password.encode("utf-8")
    salt = bcrypt.gensalt(rounds=cost_factor)
    hash_password = bcrypt.hashpw(password_byte,salt)
    return hash_password.decode("utf-8")

def verify_password(plain_password: str , hashed_password:str)->bool:
    password_byte = plain_password.encode("utf-8")
    hash_byte = hashed_password.encode("utf-8")
    return bcrypt.checkpw(password_byte,hash_byte)
def create_access_token (data: dict):
    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})

    encoded_jwt = jwt.encode(to_encode,SECRET_KEY,ALGORITHM)
    return encoded_jwt