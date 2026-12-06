from domain.models.game import Game

class WebGameMapper:    
    @staticmethod
    def to_response(game: Game) -> dict:
        return {
            'id': str(game.id),
            'board': game.board.get_board_matrix(),
            'current_player': str(game.current_player),
            'winner': str(game.board.check_winner()) if game.board.check_winner() else None,
            'is_game_over': game.board.is_game_over()
        }