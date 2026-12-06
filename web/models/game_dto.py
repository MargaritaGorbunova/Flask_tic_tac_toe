from typing import List, Optional
from pydantic import BaseModel, Field  

class MoveRequest(BaseModel):
    board: List[List[str]] = Field(..., description="Игровое поле")
    current_player: str = Field(..., description="Текущий игрок")

class GameResponse(BaseModel):
    id: str
    board: List[List[str]]
    current_player: str
    winner: Optional[str]
    is_game_over: bool