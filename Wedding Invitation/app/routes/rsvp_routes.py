from fastapi import APIRouter
from app.models.rsvp_model import RSVP
from app.config.database import rsvp_collection

router = APIRouter(prefix="/rsvp", tags=["RSVP"])

@router.post("/")
async def create_rsvp(rsvp: RSVP):
    await rsvp_collection.insert_one(rsvp.dict())
    return {"message": "RSVP submitted successfully"}
