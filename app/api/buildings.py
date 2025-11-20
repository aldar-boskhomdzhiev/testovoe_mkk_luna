from fastapi import APIRouter
from app.utils.dependencies import DBDep
from app.services.building_service import BuildingService

router = APIRouter()


@router.get("/", summary="Список всех зданий")
async def get_buildings(db: DBDep):
    """Возвращает все здания с адресами и координатами"""
    service = BuildingService(db)
    return await service.get_all_buildings()
