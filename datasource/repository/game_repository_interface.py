from abc import ABC, abstractmethod
from uuid import UUID
from typing import Optional
from domain.models.game import Game

class GameRepositoryInterface(ABC):
    @abstractmethod
    def save(self, game: Game) -> None:
        pass
    
    @abstractmethod
    def get(self, game_id: UUID) -> Optional[Game]:
        pass