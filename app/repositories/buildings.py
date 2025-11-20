from app.models.building import Building
from app.repositories.base import BaseRepository



class BuildingsRepository(BaseRepository):
    model = Building
