from scene import Scene
import pygame
import sys
from button import Button
from player import Player
from pet_sprite import PetSprite


SCREEN_WIDTH = 650
SCREEN_HEIGHT = 640



class MinigameMenu(Scene):
    def __init__(self, display, gameStateManager, pet, player,
                 button_list,saveloadmanager):
            super().__init__(display, gameStateManager, pet, player, saveloadmanager)
            self.buttons = button_list
            self.inventory = self.player.get_inventory()
            self.owned_items = self.player.get_items()
            self.owned_quantities = self.player.get_quantities()
            
            
                 

    def run(self):
        self.display.fill('teal')
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                 self.quit_game()

            for button in self.buttons:
                 button.update(event, self)



        for button in self.buttons:
            button.draw(self.display)

    

        pygame.display.flip()


    def go_back(self):
         self.gameStateManager.go_back()

    def play_toy_catcher(self):
         self.gameStateManager.set_state('toy_catcher')

    def quit_game(self):
            pygame.quit()
            sys.exit()

 




btn_toy_catcher = Button("Toy Catcher", 170, SCREEN_HEIGHT - 500, 150, 150,
                  'chartreuse4', 'chartreuse3',"cornsilk", False, False, MinigameMenu.play_toy_catcher)

btn_maze = Button("Maze Game", 330, SCREEN_HEIGHT - 500, 150, 150,
                  'chartreuse4', 'chartreuse3',"cornsilk", False, False, None)
btn_bath = Button("Bath Game", 230, SCREEN_HEIGHT - 330, 150, 150,
                  'chartreuse4', 'chartreuse3',"cornsilk", False, False, None)
#btn_shop = Button("Open Shop", 222, SCREEN_HEIGHT - 75 , 200, 50,
#                 "cadetblue", "cadetblue1","cornsilk", False, False, Inventory.open_shop)
btn_back = Button("Back", 12, SCREEN_HEIGHT - 75, 200, 50,
                  "brown3", "brown2","cornsilk", False, False, MinigameMenu.go_back)
#btn_credits = Button("Credits: ", 490, SCREEN_HEIGHT-95, 150, 75, 
#                    'lightgreen', 'lawngreen', 'white', False, False, None)


ROWS = [57, 192, 327, 462]
COLUMNS = [10, 145, 280, 415]

MINIGAME_MENU_BUTTONS = [btn_toy_catcher, btn_maze, btn_bath, btn_back]




