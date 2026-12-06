from abc import ABC, abstractmethod
from ..models.game import Game

class GameServiceInterface(ABC):    
    @abstractmethod
    def get_next_move(self, game: Game) -> tuple[int, int]:
        pass
    
    @abstractmethod
    def validate_game_state(self, game: Game, previous_board) -> bool:
        pass
    
    @abstractmethod
    def is_game_over(self, game: Game) -> bool:
        pass