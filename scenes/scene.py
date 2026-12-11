class Scene:
    '''
    Construct parent scene class that initializes
    all universal and defines an abstract run() method
    '''
    def __init__(self, display, gameStateManager, pet, player,
                 saveloadmanager):
        '''Initialize all the arguments as class attributes'''
        self.display = display
        self.gameStateManager = gameStateManager
        self.pet = pet
        self.player = player
        self.saveLoadManager = saveloadmanager

    def run():
        pass