class Container:    
    def __init__(self):
        self._singletons = {}
    
    def get_storage(self):
        from datasource.models.game_storage_model import GameStorage
        if 'storage' not in self._singletons:
            self._singletons['storage'] = GameStorage()
        return self._singletons['storage']
    
    def get_game_repository(self):
        from datasource.repository.game_repository import GameRepository
        storage = self.get_storage()
        return GameRepository(storage)
    
    def get_game_service(self):
        from domain.services.minimax_service import MinimaxService
        return MinimaxService()
    
    def get_game_controller(self):
        from web.controllers.game_controller import GameController
        repository = self.get_game_repository()
        service = self.get_game_service()
        return GameController(service, repository)