from pydantic import BaseModel, EmailStr

class RSVP(BaseModel):
    name: str
    email: EmailStr
    attending: bool
    message: str | None = None
