from .game_service_interface import GameServiceInterface
from ..models.game import Game
from ..models.board import Board
import copy

class MinimaxService(GameServiceInterface):    
    def get_next_move(self, game: Game):
        board = game.board
        best_score = float('-inf')
        best_move = None
        
        empty_cells = board.get_empty_cells()
        if not empty_cells:
            return None
        
        for row, col in empty_cells:
            board_copy = copy.deepcopy(board)
            board_copy.set_cell(row, col, -1)
            score = self._minimax(board_copy, 0, False)
            
            if score > best_score:
                best_score = score
                best_move = (row, col)
        
        return best_move
    
    def _minimax(self, board: Board, depth: int, is_maximizing: bool) -> int:
        winner = board.check_winner()
        
        if winner == -1:  
            return 10 - depth
        elif winner == 1:  
            return -10 + depth
        elif board.is_full():
            return 0
        
        if is_maximizing:
            best_score = float('-inf')
            for row, col in board.get_empty_cells():
                board_copy = copy.deepcopy(board)
                board_copy.set_cell(row, col, -1)
                score = self._minimax(board_copy, depth + 1, False)
                best_score = max(score, best_score)
            return best_score
        else:
            best_score = float('inf')
            for row, col in board.get_empty_cells():
                board_copy = copy.deepcopy(board)
                board_copy.set_cell(row, col, 1)
                score = self._minimax(board_copy, depth + 1, True)
                best_score = min(score, best_score)
            return best_score
    
    def validate_game_state(self, game: Game, previous_board) -> bool:
        prev_board = previous_board
        curr_board = game.board.get_board_matrix()
        
        changes = 0
        for i in range(3):
            for j in range(3):
                if prev_board[i][j] != curr_board[i][j]:
                    changes += 1
                    if curr_board[i][j] != 1 or prev_board[i][j] != 0:
                        return False
        
        return changes == 1
    
    def is_game_over(self, game: Game) -> bool:
        return game.board.is_game_over()