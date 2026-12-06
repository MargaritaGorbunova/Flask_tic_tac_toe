from flask import Flask
from di.container import Container
from web.routes.game_routes import register_routes

def create_app():
    app = Flask(__name__)
    
    container = Container()
    
    game_controller = container.get_game_controller()
    register_routes(app, game_controller)
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)