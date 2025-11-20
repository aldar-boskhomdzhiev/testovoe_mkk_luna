from sqlalchemy import select, text
from app.models.activity import Activity
from app.repositories.base import BaseRepository


class ActivityRepository(BaseRepository):
    model = Activity

    async def get_by_name(self, activity_name: str):
        """Найти активность по имени"""
        query = select(self.model).where(self.model.name == activity_name)
        result = await self.session.execute(query)
        return result.scalars().first()

    async def get_all_descendant_ids(self, activity_id: int, max_level: int = 3) -> list[int]:
        """Рекурсивно получить все ID потомков активности (включая саму) до max_level уровней"""
        recursive_query = text("""
            WITH RECURSIVE activity_tree AS (
                SELECT id, parent_id, 0 as level
                FROM activities
                WHERE id = :activity_id
                
                UNION ALL
                
                SELECT a.id, a.parent_id, at.level + 1 as level
                FROM activities a
                INNER JOIN activity_tree at ON a.parent_id = at.id
                WHERE at.level < :max_level
            )
            SELECT id FROM activity_tree
        """)
        
        result = await self.session.execute(
            recursive_query,
            {"activity_id": activity_id, "max_level": max_level}
        )
        ids = [row[0] for row in result.fetchall()]
        return ids

    async def get_activity_ids_by_name_with_descendants(
        self, 
        activity_name: str, 
        max_level: int = 3
    ) -> list[int]:
        """Найти активность по имени и получить все ID её потомков. Возвращает [] если не найдена."""
        activity = await self.get_by_name(activity_name)
        if not activity:
            return []
        
        return await self.get_all_descendant_ids(activity.id, max_level)

