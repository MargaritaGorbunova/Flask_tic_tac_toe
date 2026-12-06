from typing import List, Optional

class Board:
    def __init__(self, board: Optional[List[List[int]]] = None):
        if board is None:
            self._board = [[0 for _ in range(3)] for _ in range(3)]
        else:
            self._board = board
    
    def get_cell(self, row: int, col: int) -> int:
        return self._board[row][col]
    
    def set_cell(self, row: int, col: int, value: int) -> None:
        if self._board[row][col] != 0:
            raise ValueError("Cell is already occupied")
        if value not in [1, -1]:
            raise ValueError("Value must be 1 (X) or -1 (O)")
        self._board[row][col] = value
    
    def get_board_matrix(self) -> List[List[int]]:
        return [row[:] for row in self._board]
    
    def get_board_as_string(self) -> List[List[str]]:
        string_board = []
        for row in self._board:
            string_row = []
            for cell in row:
                if cell == 1:
                    string_row.append('X')
                elif cell == -1:
                    string_row.append('O')
                else:
                    string_row.append(' ')
            string_board.append(string_row)
        return string_board
    
    def is_full(self) -> bool:
        for row in self._board:
            if 0 in row:
                return False
        return True
    
    def get_empty_cells(self) -> List[tuple]:
        empty = []
        for i in range(3):
            for j in range(3):
                if self._board[i][j] == 0:
                    empty.append((i, j))
        return empty
    
    def check_winner(self) -> Optional[int]:
        for row in self._board:
            if row[0] == row[1] == row[2] != 0:
                return row[0]
        
        for col in range(3):
            if (self._board[0][col] == self._board[1][col] == 
                self._board[2][col] != 0):
                return self._board[0][col]
        
        if (self._board[0][0] == self._board[1][1] == 
            self._board[2][2] != 0):
            return self._board[0][0]
        
        if (self._board[0][2] == self._board[1][1] == 
            self._board[2][0] != 0):
            return self._board[0][2]
        
        return None
    
    def is_game_over(self) -> bool:
        return self.check_winner() is not None or self.is_full()