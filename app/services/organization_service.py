from typing import Optional
from app.schemas.organization import OrganizationBase, OrganizationRead, OrganizationWithBuilding
from app.utils.db_manager import DBManager


class OrganizationService:
    """Бизнес-логика для работы с организациями"""

    def __init__(self, db: DBManager):
        self.db = db

    async def get_organizations_by_building(self, building_id: int) -> list[OrganizationBase]:
        """Список организаций в здании"""
        return await self.db.organization.get_by_building(building_id)

    async def get_organizations_by_activity(
        self,
        activity_name: str,
        max_level: int = 3
    ) -> list[OrganizationBase]:
        """
        Поиск организаций по виду деятельности с учетом иерархии.
        Находит организации с указанной деятельностью и всеми её потомками до max_level.
        """
        if max_level < 1 or max_level > 10:
            raise ValueError("max_level должен быть от 1 до 10")
        
        return await self.db.organization.get_by_activity(
            activity_name=activity_name,
            activity_repo=self.db.activity,
            max_level=max_level
        )

    async def search_organizations_by_name(self, name: str) -> list[OrganizationRead]:
        """Поиск по названию (частичное совпадение, без учета регистра). Возвращает полную информацию."""
        if not name or not name.strip():
            return []
        
        return await self.db.organization.get_by_name(name.strip())

    async def get_organizations_in_rectangle(
        self,
        min_lat: float,
        max_lat: float,
        min_lon: float,
        max_lon: float
    ) -> list[OrganizationWithBuilding]:
        """Организации в прямоугольнике координат"""
        if min_lat >= max_lat:
            raise ValueError("min_lat должен быть меньше max_lat")
        if min_lon >= max_lon:
            raise ValueError("min_lon должен быть меньше max_lon")
        
        if not (-90 <= min_lat <= 90) or not (-90 <= max_lat <= 90):
            raise ValueError("Широта должна быть от -90 до 90")
        if not (-180 <= min_lon <= 180) or not (-180 <= max_lon <= 180):
            raise ValueError("Долгота должна быть от -180 до 180")
        
        return await self.db.organization.get_in_rectangle(
            min_lat=min_lat,
            max_lat=max_lat,
            min_lon=min_lon,
            max_lon=max_lon
        )

    async def get_organization_by_id(self, organization_id: int) -> Optional[OrganizationRead]:
        """Получить организацию по ID с полной информацией"""
        if organization_id <= 0:
            raise ValueError("organization_id должен быть положительным числом")
        
        return await self.db.organization.get_by_id(organization_id)

