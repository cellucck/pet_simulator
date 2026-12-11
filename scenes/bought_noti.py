from scenes.scene import Scene
import pygame
import sys
from parent_classes.button import Button


SCREEN_WIDTH = 650
SCREEN_HEIGHT = 640

class DidBuy(Scene):
    '''Confimration Screen for when a user successfully purchases an item'''
    def __init__(self, display, gameStateManager, pet, player, saveloadmanager, button_list):
        super().__init__(display, gameStateManager, pet, player, saveloadmanager)
        self.buttons = button_list
        self.sprites_list = pygame.sprite.Group()
        
    def run(self):
        '''Run game loop for purchase confirmation screen'''
        self.display.fill('chartreuse3')
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            # Check for button updates
            for button in self.buttons:
                button.update(event, self)
        

        for button in self.buttons:
            button.draw(self.display)
        self.sprites_list.draw(self.display)


    def open_shop(self):
        '''Return to shop game state. Invoked by btn_advance'''
        self.gameStateManager.set_state('shop')
        

# Create display elements for purchase confirmation window, used in game_engine.py
btn_window = Button(f"Successful Purchase!!", 120, 220, 400, 230,
                        "chartreuse1", "chartreuse1", "black", True, False, None)
btn_advance = Button("Huzzah!", 225, 400, 175, 40, 
                "cornsilk2", "cornsilk1", "black", False, False, DidBuy.open_shop)
DIDBUY_BUTTONS = [btn_window, btn_advance]