from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Auth Service")


class UserRegister(BaseModel):
    username: str
    email: str


class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    is_active: bool


users_db = {}
next_id = 1


@app.get("/")
def root():
    return {"service": "Auth Service", "status": "running"}


@app.post("/register", response_model=UserResponse)
def register(user: UserRegister):
    global next_id
    if user.username in [u["username"] for u in users_db.values()]:
        raise HTTPException(status_code=400, detail="Пользователь уже существует")
    new_user = {
        "id": next_id,
        "username": user.username,
        "email": user.email,
        "is_active": True,
    }
    users_db[next_id] = new_user
    next_id += 1
    return new_user


@app.get("/users/{user_id}", response_model=UserResponse)
def get_user(user_id: int):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="Пользователь не найден")
    return users_db[user_id]


@app.post("/verify/{user_id}")
def verify_user(user_id: int):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="Пользователь не найден")
    return {"user_id": user_id, "is_valid": True, "username": users_db[user_id]["username"]}
