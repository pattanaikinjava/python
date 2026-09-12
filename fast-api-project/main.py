import uuid
from fastapi import FastAPI, HTTPException, status
from app.schemas import LoginRequest, TokenResponse
from app.security import create_access_token
from app.config import settings
from fastapi import FastAPI, HTTPException, status
from app.database import ping_database

app = FastAPI(title="FastAPI + MongoDB Compass")


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/get/random-id")
def generate_random_id():
    # Note: uuid4 returns a 128-bit integer string/UUID object.
    # str(uuid.uuid4()) is recommended for standard token/ID strings.
    return str(uuid.uuid4())


@app.get("/name/{parameter}")
def get_name(parameter: int):
    name = "Unknown"
    if parameter == 1:
        name = settings.DUMMY_MESSAGE

    return {"name": f"hello, {name}!"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}


@app.post("/login", response_model=TokenResponse)
def login(payload: LoginRequest):
    if payload.username == settings.USER_NAME and payload.password == settings.PASSWORD:
        token = create_access_token(payload.username)
        return TokenResponse(access_token=token)

    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid credentials"
    )

@app.get("/health/db")
async def check_db_connection():
    is_connected = await ping_database()
    if is_connected:
        return {"status": "online", "message":  "Successfully connected to MongoDB Atlas!"}
    raise HTTPException(status_code=503, detail="Local MongoDB connection failed.")