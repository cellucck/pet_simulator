from scene import Scene
import pygame
import sys
from button import Button
from player import Player
from pet_sprite import PetSprite
from items import full_items


SCREEN_WIDTH = 650
SCREEN_HEIGHT = 640

class CantBuy(Scene):
    def __init__(self, display, gameStateManager, pet, player, saveloadmanager, buttons_list):
        super().__init__(display, gameStateManager, pet, player, saveloadmanager)
        self.buttons = buttons_list
        self.sprites_list = pygame.sprite.Group()
        self.item = None
        

        


    def run(self):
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
            self.gameStateManager.go_back()


btn_window = Button("You Can't Afford This Item :(", 120, 220, 400, 230,
                        "coral1", "coral1", "white", True, False, None)
btn_back = Button("Back", 225, 400, 175, 40, 
                "firebrick3", "firebrick1", "white", False, False, CantBuy.go_back)
CANTBUY_BUTTONS = [btn_window, btn_back]