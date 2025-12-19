from fastapi import FastAPI
from app.routes import auth_routes, rsvp_routes, admin_routes

app = FastAPI(title="Marriage Invitation App")

app.include_router(auth_routes.router)
app.include_router(rsvp_routes.router)
app.include_router(admin_routes.router)

@app.get("/")
def home():
    return {"status": "Marriage Invitation App Running"}
