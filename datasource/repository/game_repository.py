from uuid import UUID
from typing import Optional
from domain.models.game import Game
from datasource.mappers.game_mapper import GameMapper
from datasource.repository.game_repository_interface import GameRepositoryInterface

class GameRepository(GameRepositoryInterface):
    def __init__(self, storage):
        self.storage = storage
        self.mapper = GameMapper()
    
    def save(self, game: Game) -> None:
        storage_model = self.mapper.to_storage_model(game)
        self.storage.save(storage_model.id, storage_model.board_matrix)
    
    def get(self, game_id: UUID) -> Optional[Game]:
        try:
            storage_model = self.storage.get(game_id)
            return self.mapper.to_domain_model(storage_model)
        except KeyError:
            return None