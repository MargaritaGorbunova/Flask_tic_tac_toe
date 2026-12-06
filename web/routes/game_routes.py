from flask import Blueprint
from web.controllers.game_controller import GameController

def register_routes(app, game_controller: GameController):
    app.register_blueprint(game_controller.bp)