from uuid import UUID
from typing import List, Dict
from threading import Lock

class GameStorageModel:
    def __init__(self, game_id: UUID, board_matrix: List[List[int]]):
        self.id = game_id
        self.board_matrix = board_matrix

class GameStorage:
    _instance = None
    _lock = Lock()
    
    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._games = {}
                    cls._instance._storage_lock = Lock()
        return cls._instance
    
    def save(self, game_id: UUID, board_matrix: List[List[int]]) -> None:
        with self._storage_lock:
            self._games[game_id] = GameStorageModel(game_id, board_matrix)
    
    def get(self, game_id: UUID) -> GameStorageModel:
        with self._storage_lock:
            if game_id not in self._games:
                raise KeyError(f"Game {game_id} not found")
            return self._games[game_id]
    
    def exists(self, game_id: UUID) -> bool:
        with self._storage_lock:
            return game_id in self._games