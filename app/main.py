from fastapi import FastAPI

# Database
from app.database import Base, engine

# Import Models (Important for SQLAlchemy)
from app.models.user import User
from app.models.lost_item import LostItem
from app.models.found_item import FoundItem
from app.models.claim import Claim

# Import Routers
from app.routes.auth import router as auth_router
from app.routes.users import router as users_router
from app.routes.lost_items import router as lost_items_router
from app.routes.found_items import router as found_items_router
from app.routes.claims import router as claims_router
from app.routes.matches import router as matches_router
from app.routes.reports import router as reports_router

# Create database tables
Base.metadata.create_all(bind=engine)

# FastAPI App
app = FastAPI(
    title="Lost & Found Management System",
    description="Backend API for Lost & Found Management",
    version="1.0.0"
)

# Home Route
@app.get("/", tags=["Home"])
def home():
    return {
        "message": "Welcome to Lost & Found Management System",
        "docs": "/docs"
    }

# Register Routers
app.include_router(auth_router)
app.include_router(users_router)
app.include_router(lost_items_router)
app.include_router(found_items_router)
app.include_router(claims_router)
app.include_router(matches_router)
app.include_router(reports_router)