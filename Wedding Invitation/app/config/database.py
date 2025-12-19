from motor.motor_asyncio import AsyncIOMotorClient
from app.config.settings import settings

client = AsyncIOMotorClient(settings.MONGO_URL)
database = client.marriage_db

rsvp_collection = database.get_collection("rsvp")
admin_collection = database.get_collection("admin")
