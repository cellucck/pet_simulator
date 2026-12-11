from scenes.scene import Scene
import pygame
import sys
from parent_classes.button import Button


SCREEN_WIDTH = 650
SCREEN_HEIGHT = 640

class CantBuy(Scene):
    '''
    Construct CantBuy state which is just a state displays
    when a play tries to buy an item that they cannot afford
    '''
    def __init__(self, display, gameStateManager, pet, player, saveloadmanager, buttons_list):
        '''
        Initialize UsageConfirmation class with passed arguments 
        already initialzed in game_engine.py

        Arguments:
        display : pygame.screen : main display for the program
        gameStateManager : gameStateManager : manages switching between game scenes
        pet: Pet : Pet object that contains all the pet data
        player: Player : Player object that contains all user data
        button_list : list : list of all buttons for Inventory display
        saveloadmanager : saveLoadManager : object write save data to save files
        '''
        super().__init__(display, gameStateManager, pet, player, saveloadmanager)
        self.buttons = buttons_list
        self.sprites_list = pygame.sprite.Group()

    def run(self):
        '''Run CantBuy game loop'''
        self.display.fill('lightgreen')
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            for button in self.buttons:
                button.update(event, self)

        for button in self.buttons:
            button.draw(self.display)
        self.sprites_list.draw(self.display)

    def go_back(self):
        '''Return game state to previous'''
        self.gameStateManager.go_back()

## Rest of file initializes data that is imported into game_engine.py, and then
## is passed back into the CantBuy class 

# Instantiate buttons
btn_window = Button("You Can't Afford This Item :(", 120, 220, 400, 230,
                        "coral1", "coral1", "white", True, False, None)
btn_back = Button("Back", 225, 400, 175, 40, 
                "firebrick3", "firebrick1", "white", False, False, CantBuy.go_back)
CANTBUY_BUTTONS = [btn_window, btn_back]