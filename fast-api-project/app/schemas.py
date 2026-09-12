from pydantic import BaseModel

class LoginRequest(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

#pydantic model is same as java model class. It is python class used to define
# structure, model data. Usually used in fastapi for validating incoming request.