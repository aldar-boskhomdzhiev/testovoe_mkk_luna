from fastapi import APIRouter
from app.api import buildings, organizations

router = APIRouter()
router.include_router(buildings.router, prefix="/buildings", tags=["Buildings"])
router.include_router(organizations.router, prefix="/organizations", tags=["Organizations"])
