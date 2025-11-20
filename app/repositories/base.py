from sqlalchemy import select

class BaseRepository:
    model: None

    def __init__(self, session):
        self.session = session

    async def get_all(self):
        query = select(self.model)
        result = await self.session.execute(query)
        return result.scalars().all()


    async def get_filtered(self,*filter,**filter_by):
        query = (select(self.model)
                 .filter(*filter)
                 .filter_by(**filter_by))
        result = await self.session.execute(query)

        return [self.model.model_validate(obj) for obj in result.scalars().all()]




    