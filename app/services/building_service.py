from typing import List
from app.schemas.building import BuildingRead
from app.utils.db_manager import DBManager


class BuildingService:
    """Бизнес-логика для работы со зданиями"""

    def __init__(self, db: DBManager):
        self.db = db

    async def get_all_buildings(self) -> List[BuildingRead]:
        """Список всех зданий"""
        buildings = await self.db.buildings.get_all()
        return [BuildingRead.model_validate(building) for building in buildings]

