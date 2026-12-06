from flask import Blueprint, request, jsonify
from uuid import UUID
from domain.models.game import Game
from domain.models.board import Board
import traceback

class GameController:    
    def __init__(self, game_service, game_repository):
        self.game_service = game_service
        self.game_repository = game_repository
        self.bp = Blueprint('game', __name__)
        self._register_routes()
    
    def _register_routes(self):
        self.bp.add_url_rule(
            '/game/<uuid:game_id>',
            'make_move',
            self.make_move,
            methods=['POST']
        )
    
    def _convert_to_int_matrix(self, string_matrix):
        int_matrix = []
        for row in string_matrix:
            int_row = []
            for cell in row:
                if cell == 'X':
                    int_row.append(1)
                elif cell == 'O':
                    int_row.append(-1)
                else:
                    int_row.append(0)
            int_matrix.append(int_row)
        return int_matrix
    
    def _convert_to_string_matrix(self, int_matrix):
        string_matrix = []
        for row in int_matrix:
            string_row = []
            for cell in row:
                if cell == 1:
                    string_row.append('X')
                elif cell == -1:
                    string_row.append('O')
                else:
                    string_row.append(' ')
            string_matrix.append(string_row)
        return string_matrix
    
    def _int_to_player_str(self, value):
        if value == 1:
            return 'X'
        elif value == -1:
            return 'O'
        return None
    
    def make_move(self, game_id: UUID):
        try:
            data = request.get_json()
            print(f"\n__New request__")
            print(f"Game ID: {game_id}")
            
            if not data or 'board' not in data:
                return jsonify({'error': 'Invalid request: board required'}), 400
            
            new_board_str = data.get('board')
            
            is_empty_board = all(cell == ' ' for row in new_board_str for cell in row)
            
            if is_empty_board:
                print("Empty field - restarting the game")
                game = Game(game_id)
                self.game_repository.save(game)
                
                winner = game.board.check_winner()
                response_data = {
                    'id': str(game.id),
                    'board': self._convert_to_string_matrix(game.board.get_board_matrix()),
                    'current_player': self._int_to_player_str(game.current_player),
                    'winner': self._int_to_player_str(winner) if winner else None,
                    'is_game_over': game.board.is_game_over()
                }
                print(f"The game has been restarted")
                return jsonify(response_data), 200
            
            game = self.game_repository.get(game_id)
            if not game:
                print(f"Creating new game {game_id}")
                game = Game(game_id)
                self.game_repository.save(game)
            
            current_board = game.board.get_board_matrix()
            print(f"Current board: {current_board}")
            print(f"New board: {new_board_str}")
            
            new_board_int = self._convert_to_int_matrix(new_board_str)
            
            move_row, move_col = None, None
            changes = 0
            for i in range(3):
                for j in range(3):
                    if current_board[i][j] != new_board_int[i][j]:
                        changes += 1
                        move_row, move_col = i, j
            
            if changes == 0:
                return jsonify({'error': 'No move detected'}), 400
            if changes > 1:
                return jsonify({'error': 'Multiple changes detected'}), 400
            
            if new_board_int[move_row][move_col] != 1:
                return jsonify({'error': 'Player must play X'}), 400
            
            if current_board[move_row][move_col] != 0:
                return jsonify({'error': 'Cell is already occupied'}), 400
            
            try:
                game.make_move(move_row, move_col, 1)
                print(f"Player moved to ({move_row}, {move_col})")
            except ValueError as e:
                return jsonify({'error': str(e)}), 400
            
            if not game.board.is_game_over():
                computer_move = self.game_service.get_next_move(game)
                if computer_move:
                    row, col = computer_move
                    print(f"Computer moving to ({row}, {col})")
                    if game.board.get_cell(row, col) == 0:
                        try:
                            game.make_move(row, col, -1)
                            print(f"Computer moved to ({row}, {col})")
                        except ValueError as e:
                            print(f"Computer move error: {e}")
            
            self.game_repository.save(game)
            print(f"Game saved")
            
            winner = game.board.check_winner()
            response_data = {
                'id': str(game.id),
                'board': self._convert_to_string_matrix(game.board.get_board_matrix()),
                'current_player': self._int_to_player_str(game.current_player),
                'winner': self._int_to_player_str(winner) if winner else None,
                'is_game_over': game.board.is_game_over()
            }
            
            print(f"Response board: {response_data['board']}")
            print("__End of request__\n")
            return jsonify(response_data), 200
            
        except Exception as e:
            print(f"ERROR: {e}")
            print(traceback.format_exc())
            return jsonify({'error': f'Internal server error: {str(e)}'}), 500