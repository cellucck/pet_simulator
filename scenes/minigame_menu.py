from scenes.scene import Scene
import pygame
import sys
from parent_classes.button import Button
from data_files.player import Player
from parent_classes.pet_sprite import PetSprite


SCREEN_WIDTH = 650
SCREEN_HEIGHT = 640



class MinigameMenu(Scene):
    def __init__(self, display, gameStateManager, pet, player,
                 button_list, sprites_list ,saveloadmanager):
            super().__init__(display, gameStateManager, pet, player, saveloadmanager)
            self.sprites = sprites_list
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


        self.sprites.draw(self.display)
        for button in self.buttons:
            button.draw(self.display)

    

        pygame.display.flip()


    def go_back(self):
         self.gameStateManager.go_back()

    def play_toy_catcher(self):
         ticks_since = self.player.get_play_log()[1]
         if ticks_since > 25:
          self.player.update_play_log('toy_catcher')
          self.gameStateManager.set_state('toy_catcher')
         else:
              print('This game is on cooldown!!')

    def play_bath_game(self):
          ticks_since = self.player.get_play_log()[0]
          if ticks_since > 25:
               self.player.update_play_log('bath_game')
               self.gameStateManager.set_state('bath_game')
          else:
               print('This game is on cooldown!!')

    def quit_game(self):
            pygame.quit()
            sys.exit()

 




btn_toy_catcher = Button("Toy Catcher", 92, SCREEN_HEIGHT - 210, 200, 50,
                  'cornsilk3', 'cornsilk1',"black", False, False, MinigameMenu.play_toy_catcher)

btn_maze = Button("Maze Game", 330, SCREEN_HEIGHT - 500, 150, 150,
                  'chartreuse4', 'chartreuse3',"cornsilk", False, False, None)
btn_bath = Button("Bath Game", 365, SCREEN_HEIGHT - 210, 200, 50,
                   'cornsilk3', 'cornsilk1',"black", False, False, MinigameMenu.play_bath_game)
#btn_shop = Button("Open Shop", 222, SCREEN_HEIGHT - 75 , 200, 50,
#                 "cadetblue", "cadetblue1","cornsilk", False, False, Inventory.open_shop)
btn_back = Button("Back", 12, SCREEN_HEIGHT - 75, 200, 50,
                  "brown3", "brown2","cornsilk", False, False, MinigameMenu.go_back)
#btn_credits = Button("Credits: ", 490, SCREEN_HEIGHT-95, 150, 75, 
#                    'lightgreen', 'lawngreen', 'white', False, False, None)

new_size = (250, 250)
bath_game_image = pygame.image.load('assets/game_screenshots/bathgame.png')
bath_game_image = pygame.transform.scale(bath_game_image, new_size)

toy_catcher_game_image = pygame.image.load('assets/game_screenshots/toycatcher.png')
toy_catcher_game_image = pygame.transform.scale(toy_catcher_game_image, new_size)


bath_game_sprite = PetSprite(bath_game_image, bath_game_image, bath_game_image, 340, 175)
toy_catcher_game_sprite = PetSprite(toy_catcher_game_image, toy_catcher_game_image, toy_catcher_game_image, 65, 175)
IMAGE_SPRITES = pygame.sprite.Group()
IMAGE_SPRITES.add(bath_game_sprite)
IMAGE_SPRITES.add(toy_catcher_game_sprite)

ROWS = [57, 192, 327, 462]
COLUMNS = [10, 145, 280, 415]

MINIGAME_MENU_BUTTONS = [btn_toy_catcher, btn_bath, btn_back]




