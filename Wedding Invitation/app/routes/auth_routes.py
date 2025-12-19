from fastapi import APIRouter, HTTPException
from app.security.password import verify_password
from app.security.jwt_handler import create_access_token

router = APIRouter(prefix="/auth", tags=["Auth"])

ADMIN_USER = "admin"
ADMIN_PASS_HASH = "$2b$12$examplehash"

@router.post("/login")
def login(username: str, password: str):
    if username != ADMIN_USER:
        raise HTTPException(status_code=401)

    if not verify_password(password, ADMIN_PASS_HASH):
        raise HTTPException(status_code=401)

    token = create_access_token({"sub": username})
    return {"access_token": token, "token_type": "bearer"}
