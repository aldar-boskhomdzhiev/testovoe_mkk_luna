from fastapi import APIRouter, Query, Depends, HTTPException

from app.utils.dependencies import DBDep
from app.services.organization_service import OrganizationService

router = APIRouter()


@router.get("/", summary="Список организаций в здании")
async def get_organizations(building_id: int, db: DBDep):
    """Возвращает все организации, находящиеся в указанном здании"""
    service = OrganizationService(db)
    return await service.get_organizations_by_building(building_id)


@router.get("/activity/{activity_name}", summary="Поиск организаций по виду деятельности")
async def get_organizations_by_activity(
    db: DBDep,
    activity_name: str,
    max_level: int = Query(3, ge=1, le=10, description="Максимальный уровень вложенности для поиска (по умолчанию 3)"),
):
    """
    Ищет организации по виду деятельности с учетом иерархии.
    Пример: IT услуги
    """
    service = OrganizationService(db)
    try:
        return await service.get_organizations_by_activity(activity_name, max_level)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/search", summary="Поиск организаций по названию")
async def search_organizations_by_name(
    db: DBDep,
    name: str = Query(..., example="ООО Альфа", description="Название организации для поиска"),
):
    """Ищет организации по части названия без учета регистра. Возвращает полную информацию: здание, телефоны и виды деятельности"""
    service = OrganizationService(db)
    return await service.search_organizations_by_name(name)


@router.get("/in-rectangle", summary="Организации в прямоугольнике координат")
async def get_buildings_in_rectangle(
    db: DBDep,
    min_lat: float = Query(..., example= -90, description="Минимальная широта (latitude)"),
    max_lat: float = Query(..., example= 90, description="Максимальная широта (latitude)"),
    min_lon: float = Query(..., example= -90, description="Минимальная долгота (longitude)"),
    max_lon: float = Query(..., example= 90, description="Максимальная долгота (longitude)"),
):
    """Находит все организации, здания которых находятся в указанном прямоугольнике координат"""
    service = OrganizationService(db)
    try:
        return await service.get_organizations_in_rectangle(
            min_lat=min_lat,
            max_lat=max_lat,
            min_lon=min_lon,
            max_lon=max_lon
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/{organization_id}", summary="Получить организацию по ID")
async def get_organizations_by_id(
    db: DBDep,
    organization_id: int,
):
    """Возвращает полную информацию об организации: базовые данные, здание, телефоны и виды деятельности"""
    service = OrganizationService(db)
    try:
        organization = await service.get_organization_by_id(organization_id)
        if organization is None:
            raise HTTPException(status_code=404, detail=f"Организация с ID {organization_id} не найдена")
        return organization
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))