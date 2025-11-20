from app.repositories.buildings import BuildingsRepository
from app.repositories.organization import OrganizationRepository
from app.repositories.activity import ActivityRepository


class DBManager:
    def __init__(self, session_factory):
        self.session_factory = session_factory

    async def __aenter__(self):
        self.session = self.session_factory

        self.buildings = BuildingsRepository(self.session)
        self.organization = OrganizationRepository(self.session)
        self.activity = ActivityRepository(self.session)

        return self

    async def __aexit__(self, *args):
       await self.session.rollback()
       await self.session.close()


    async def commit(self):
        await self.session.commit()