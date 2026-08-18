from fastapi import FastAPI
from app.db.database import Base,engine
from app.models.user import User
import app.routers.auth as authen

app = FastAPI(
    title="Manager DevConnect"
)

Base.metadata.create_all(bind = engine)
app.include_router(authen.router)


@app.get("/")
def get_root():
    return{"message": "Server is working"}