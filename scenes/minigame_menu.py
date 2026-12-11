from scenes.scene import Scene
import pygame
import sys
from parent_classes.button import Button
from parent_classes.pet_sprite import PetSprite

SCREEN_WIDTH = 650
SCREEN_HEIGHT = 640

class MinigameMenu(Scene):
     '''
     Create blueprint for MinigameMenu gamestate where a user can select
     which minigame they want to play and switch states to
     '''
     def __init__(self, display, gameStateManager, pet, player,
                 button_list, sprites_list ,saveloadmanager):
          '''
          Initialize Shop class with passed arguments already initialzed in game_engine.py

          Arguments:
          display : pygame.screen : main display for the program
          gameStateManager : gameStateManager : manages switching between game scenes
          pet: Pet : Pet object that contains all the pet data
          player: Player : Player object that contains all user data
          button_list : list : list of all buttons for Inventory display
          sprites_list : sprite.Group: static sprites for display
          items : list : items to get displayed in shop window
          saveloadmanager : saveLoadManager : object write save data to save files
          '''
          super().__init__(display, gameStateManager, pet, player, saveloadmanager)
          self.sprites = sprites_list
          self.buttons = button_list
          self.inventory = self.player.get_inventory()
          self.owned_items = self.player.get_items()
          self.owned_quantities = self.player.get_quantities()

     def run(self):
          '''Run Minigame menu game loop'''
          self.display.fill('teal')
          for event in pygame.event.get():
               if event.type == pygame.QUIT:
                 self.quit_game()

               for button in self.buttons:
                 button.update(event, self)

          self.sprites.draw(self.display)
          for button in self.buttons:
               button.draw(self.display)
          self.update_credits()
    
          pygame.display.flip()

     def go_back(self):
         '''Return game state to last active state'''
         self.gameStateManager.go_back()

     def play_toy_catcher(self):
         '''
         Check if the toy_catcher cooldown has completed,
         then proceed accordingly:
         - Switch game state to toy_catcher if cooldown over
         - Display Cooldown message, no state switch
         '''
         # Play_log returns a list, toy_catcher is index 1
         ticks_since = self.player.get_play_log()[1]

         # 25 is cooldown amount
         if ticks_since > 25:
          # Update play_log to 0 and then switch state
          self.player.update_play_log('toy_catcher')
          self.gameStateManager.set_state('toy_catcher')
         else:
              print('This game is on cooldown!!')

     def play_bath_game(self):
          '''
          Check if the bath_game cooldown has completed,
          then proceed accordingly:
          - Switch game state to bath_game if cooldown over
          - Display Cooldown message, no state switch
          '''
          ticks_since = self.player.get_play_log()[0]
          if ticks_since > 25:
               self.player.update_play_log('bath_game')
               self.gameStateManager.set_state('bath_game')
          else:
               print('This game is on cooldown!!')

     def quit_game(self):
          pygame.quit()
          sys.exit()

     def update_credits(self):
          '''Update credit button to reflect current player credit data'''
          self.buttons[-1] = Button(
             f"Credits: {self.player.get_credits()}", 490, SCREEN_HEIGHT- 95, 150, 75, 
               'lightgreen', 'lightgreen', 'white', False, False, None)
          
## Rest of file initializes data that is imported into game_engine.py, and then
## is passed back into the MinigameMenu class 

# Instantiate buttons and store buttons   
btn_toy_catcher = Button("Toy Catcher", 92, SCREEN_HEIGHT - 210, 200, 50,
                         
                  'cornsilk3', 'cornsilk1',"black", False, False, MinigameMenu.play_toy_catcher)

btn_maze = Button("Maze Game", 330, SCREEN_HEIGHT - 500, 150, 150,
                  'chartreuse4', 'chartreuse3',"cornsilk", False, False, None)
btn_bath = Button("Bath Game", 365, SCREEN_HEIGHT - 210, 200, 50,
                   'cornsilk3', 'cornsilk1',"black", False, False, MinigameMenu.play_bath_game)

btn_back = Button("Back", 12, SCREEN_HEIGHT - 75, 200, 50,
                  "brown3", "brown2","cornsilk", False, False, MinigameMenu.go_back)
btn_credits = Button("Credits: ", 490, SCREEN_HEIGHT-95, 150, 75, 
                   'lightgreen', 'lawngreen', 'white', False, False, None)

MINIGAME_MENU_BUTTONS = [btn_toy_catcher, btn_bath, btn_back, btn_credits]

# Create Images (screenshots of minigames) and respective sprites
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