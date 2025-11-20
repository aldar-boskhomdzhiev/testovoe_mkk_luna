from sqlalchemy.orm import selectinload
from sqlalchemy import select
from app.models.building import Building
from app.models.organization import Organization, organization_activity
from app.repositories.base import BaseRepository
from app.schemas.organization import OrganizationBase, OrganizationWithBuilding, OrganizationRead


class OrganizationRepository(BaseRepository):
    model = Organization

    async def get_by_building(self, building_id: int):
        query = select(self.model).where(self.model.building_id == building_id)
        result = await self.session.execute(query)
        organizations = result.scalars().all()

        return [OrganizationBase.model_validate(obj) for obj in organizations]

    async def get_by_activity(
        self, 
        activity_name: str, 
        activity_repo=None,
        max_level: int = 3
    ):
        """Организации по виду деятельности с учетом иерархии (включая потомков до max_level)"""
        activity_ids = await activity_repo.get_activity_ids_by_name_with_descendants(
            activity_name, 
            max_level
        )
        
        if not activity_ids:
            return []
        
        query = (
            select(Organization)
            .join(organization_activity, Organization.id == organization_activity.c.organization_id)
            .where(organization_activity.c.activity_id.in_(activity_ids))
            .distinct()
        )
        result = await self.session.execute(query)
        organizations = result.scalars().all()
        return [OrganizationBase.model_validate(org) for org in organizations]

    async def get_by_name(self, name: str):
        """Поиск по названию (частичное совпадение, без учета регистра). Возвращает полную информацию."""
        query = (
            select(Organization)
            .options(
                selectinload(Organization.building),
                selectinload(Organization.phones),
                selectinload(Organization.activities),
            )
            .where(Organization.name.ilike(f"%{name}%"))
        )
        result = await self.session.execute(query)
        organizations = result.scalars().all()
        return [OrganizationRead.model_validate(org) for org in organizations]

    async def get_in_rectangle(
            self,
            min_lat: float,
            max_lat: float,
            min_lon: float,
            max_lon: float
    ):
        query = (
            select(
                Organization.id,
                Organization.name,
                Organization.building_id,
                Building.address
            )
            .join(Building, Building.id == Organization.building_id)
            .where(Building.latitude.between(min_lat, max_lat))
            .where(Building.longitude.between(min_lon, max_lon))
        )
        result = await self.session.execute(query)
        rows = result.all()
        return [OrganizationWithBuilding.model_validate({
            "id": r.id,
            "name": r.name,
            "building_id": r.building_id,
            "address": r.address
        }) for r in rows]

    async def get_by_id(self, organization_id: int):
        query = (
            select(Organization)
            .options(
                selectinload(Organization.building),
                selectinload(Organization.phones),
                selectinload(Organization.activities),
            )
            .where(Organization.id == organization_id)
        )
        result = await self.session.execute(query)
        organization = result.scalars().first()
        return (
            OrganizationRead.model_validate(organization)
            if organization
            else None
        )