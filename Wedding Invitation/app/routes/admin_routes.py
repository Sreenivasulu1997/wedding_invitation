from fastapi import APIRouter, Depends
from app.dependencies.auth import get_current_admin
from app.config.database import rsvp_collection

router = APIRouter(prefix="/admin", tags=["Admin"])

@router.get("/guests")
async def guest_list(admin=Depends(get_current_admin)):
    guests = []
    async for g in rsvp_collection.find():
        g["_id"] = str(g["_id"])
        guests.append(g)
    return guests
