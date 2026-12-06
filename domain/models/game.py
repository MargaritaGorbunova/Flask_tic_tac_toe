from uuid import UUID, uuid4
from typing import Optional
from .board import Board

class Game:    
    def __init__(self, game_id: Optional[UUID] = None, board: Optional[Board] = None):
        self.id = game_id or uuid4()
        self.board = board or Board()
        self.current_player = 1  
    
    def make_move(self, row: int, col: int, player: int) -> bool:
        if self.current_player != player:
            raise ValueError("Not your turn")
        
        if self.board.is_game_over():
            raise ValueError("Game is already over")
        
        try:
            self.board.set_cell(row, col, player)
            self.current_player = -player 
            return True
        except ValueError as e:
            raise ValueError(f"Invalid move: {e}")
    
    def to_dict(self) -> dict:
        winner = self.board.check_winner()
        return {
            'id': str(self.id),
            'board': self.board.get_board_as_string(),
            'current_player': 'X' if self.current_player == 1 else 'O',
            'winner': 'X' if winner == 1 else 'O' if winner == -1 else None,
            'is_game_over': self.board.is_game_over()
        }