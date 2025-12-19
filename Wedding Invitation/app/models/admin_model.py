from pydantic import BaseModel

class Admin(BaseModel):
    username: str
    hashed_password: str
