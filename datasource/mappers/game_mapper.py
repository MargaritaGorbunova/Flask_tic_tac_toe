from domain.models.game import Game
from domain.models.board import Board
from datasource.models.game_storage_model import GameStorageModel

class GameMapper: 
    @staticmethod
    def to_storage_model(game: Game) -> GameStorageModel:
        return GameStorageModel(game.id, game.board.get_board_matrix())
    
    @staticmethod
    def to_domain_model(storage_model: GameStorageModel) -> Game:
        board_matrix = storage_model.board_matrix
        board = Board(board_matrix)
        return Game(storage_model.id, board)