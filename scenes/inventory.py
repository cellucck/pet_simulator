from scenes.scene import Scene
import pygame
import sys
from parent_classes.button import Button
from parent_classes.pet_sprite import PetSprite


SCREEN_WIDTH = 650
SCREEN_HEIGHT = 640



class Inventory(Scene):
    '''
    Blueprint inventory game state where we display up to 16
    items that they player has stored in their inventory. Items
    can be equipped/used by clicking on their box on the inventory
    screen
    '''
    def __init__(self, display, gameStateManager, pet, player,
                 button_list,saveloadmanager):
          '''
          Initialize Home class with passed arguments already initialzed in game_engine.py

          Arguments:
          display : pygame.screen : main display for the program
          gameStateManager : gameStateManager : manages switching between game scenes
          pet: Pet : Pet object that contains all the pet data
          player: Player : Player object that contains all user data
          button_list : list : list of all buttons for Inventory display
          saveloadmanager : saveLoadManager : object write save data to save files
          '''
          super().__init__(display, gameStateManager, pet, player, saveloadmanager)

          # Detect the current filter stored in Player data
          self.filter = self.player.get_current_filter()
          self.buttons = button_list

          # Copy full inventory, lists of items and quantities from player data
          self.inventory = self.player.get_inventory()
          self.owned_items = self.player.get_items()
          self.owned_quantities = self.player.get_quantities()
          
          # Standardize Inventory grid positions for uniform display
          self.rows = [57, 192, 327, 462]
          self.columns = [10, 145, 280, 415] 
          self.item_slots = {
                    1:(self.rows[0], self.columns[0]), 2:(self.rows[1], self.columns[0]),
                    3:(self.rows[2], self.columns[0]), 4:(self.rows[3], self.columns[0]),
                    5:(self.rows[0], self.columns[1]), 6:(self.rows[1], self.columns[1]),
                    7:(self.rows[2], self.columns[1]), 8:(self.rows[3], self.columns[1]),
                    9:(self.rows[0], self.columns[2]), 10:(self.rows[1], self.columns[2]),
                    11:(self.rows[2], self.columns[2]), 12:(self.rows[3], self.columns[2]),
                    13:(self.rows[0], self.columns[3]), 14:(self.rows[1], self.columns[3]),
                    15:(self.rows[2], self.columns[3]), 16:(self.rows[3], self.columns[3])  
               }

          self.owned_item_sprites = pygame.sprite.Group()

          # Call to draw any items that the player already has in inventory
          self.draw_owned_items()
               
                 

    def run(self):
          '''Run game loop for Inventory game state'''
          self.display.fill('teal')
          for event in pygame.event.get():
               if event.type == pygame.QUIT:
                    self.quit_game()

               for button in self.buttons:
                    button.update(event, self)

          # Detect any changes in inventory filter, update, draw filtered items
          if self.filter != self.player.get_current_filter():
               self.filter = self.player.get_current_filter()
               self.draw_owned_items()
          
          for button in self.buttons:
               button.draw(self.display)
          self.update_credits()

          # Detect changes between player's inventory items and its
          # Copy in Inventory class, update and redraw inventory
          if self.player.get_items() != self.owned_items:
               self.owned_items = self.player.get_items()
               self.draw_owned_items()

          # Detect changes between player's inventory quantities and its
          # Copy in Inventory class, update and redraw inventory
          if self.player.get_quantities() != self.owned_quantities:
               self.owned_quantities = self.player.get_quantities()
               self.draw_owned_items()
               

          self.owned_item_sprites.draw(self.display)
     
          pygame.display.flip()

    def open_shop(self):
         '''Switch game state to Shop'''
         self.gameStateManager.set_state('shop')

    def open_home(self):
         '''Switch game state to Home'''
         self.gameStateManager.set_state('home')

    def go_back(self):
         '''Return to last game state stored in gameStateManager'''
         self.gameStateManager.go_back()

    def quit_game(self):
          pygame.quit()
          sys.exit()

    def draw_owned_items(self):
         '''
         Draw all the sprite of owned items based on the
         current filter applied (if no filter then draw
         all inventory items)
         '''
         # Empty sprite group and initialize list as empty
         self.owned_item_sprites.empty()
         owned_items = []

         # Check current filter, if 'none' then draw all items
         if self.filter == 'none':
          owned_items = list(self.inventory.keys())

         # If filter applied, add all items in that category
         # to owned_items to be displayed
         else: 
          owned_items = []
          for item in self.inventory.keys():
               if item.get_filter() == self.filter:
                    owned_items.append(item)

         # Iterate through each available inventory slot (16)
         for i in range(16):
            
          # Executes if there are still items left to draw
          if i < len(owned_items):  
               new_size = (100, 100)
               item = owned_items[i]
               quantity = self.inventory[item]
               image = pygame.image.load(item.get_image_path())
               image = pygame.transform.scale(image, new_size)
               location = self.item_slots[i+1]
               x = location[0]
               y = location[1]
               self.buttons[i+3] = Button(f"Count: {quantity}", x, y, 125, 125, 'bisque2', 
                         'blanchedalmond', 'black',
                         True, True, Inventory.inspect_item)
               new_sprite = PetSprite(image, image, image, x+15, y+25)
               self.owned_item_sprites.add(new_sprite)

          # Executes when there are no items left draw, sets
          # inventory slots back to basic placeholder buttons
          else:
               location = self.item_slots[i+1]
               x = location[0]
               y = location[1]
               self.buttons[i+3] = Button(f"", x, y, 125, 125, 'bisque2', 
                    'blanchedalmond', 'black',
                    True, True, Inventory.inspect_item)
              

    def inspect_item(self):
        '''
        Retrieve current mouse position and determine item
        that is in that slot. Then set game state to
        usage_confirmation which will allow the player to
        use/equip an item based on its item type
        '''
        mouse_pos = pygame.mouse.get_pos()
        for i in range(len(self.owned_items)):
          button = self.buttons[i+3]
          product = self.owned_items[i]
          if button.rect.collidepoint(mouse_pos):
               # Set product as temp variable in Player object
               self.player.set_unconfirmed_item(product)
               self.gameStateManager.set_state('usage')
               self.update_inventory()

            
        

    def update_credits(self):
          '''Update credit button to reflect current player credit data'''
          self.buttons[2] = Button(
             f"Credits: {self.player.get_credits()}", 465, SCREEN_HEIGHT- 75, 175, 50, 
               'lightgreen', 'lightgreen', 'white', False, False, None)

    def update_inventory(self):
          '''
          Retrieves updated player inventory data upon purchase
          and draws item sprites in appropriate inventory slots
          '''
          owned_items = list(self.inventory.keys())
          for i in range(len(owned_items)):
            if i < 16:      # Will only draw first 16 items in inventory
               new_size = (100, 100)
               item = owned_items[i]

               # Retrieve item quantity from inventory dict
               quantity = self.inventory[item]
               image = pygame.image.load(item.get_image_path())
               image = pygame.transform.scale(image, new_size)

               # Determine the accurate inventory slot to edit
               location = self.item_slots[i+1]
               x = location[0]
               y = location[1]

               # Change the place holder button to include item quantity
               self.buttons[i+3] = Button(f"Count: {quantity}", x, y, 125, 125, 'bisque2', 
                         'blanchedalmond', 'black',
                         True, True, Inventory.inspect_item)
               new_sprite = PetSprite(image, image, image, x+15, y+25)
               self.owned_item_sprites.add(new_sprite)
               self.owned_item_sprites.draw(self.display)

## Rest of file initializes data that is imported into game_engine.py, and then
## is passed back into the Inventory class 

# Instantiate buttons
btn_home = Button("Home", 432, SCREEN_HEIGHT - 75, 200, 50,
                  'chartreuse4', 'chartreuse3',"cornsilk",
                  False, False, Inventory.open_home)

btn_shop = Button("Open Shop", 222, SCREEN_HEIGHT - 75 , 200, 50,
                 "cadetblue", "cadetblue1","cornsilk",
                 False, False, Inventory.open_shop)

btn_back = Button("Back", 12, SCREEN_HEIGHT - 75, 200, 50,
                  "brown3", "brown2","cornsilk",
                  False, False, Inventory.go_back)

btn_credits = Button("Credits: ", 490, SCREEN_HEIGHT-95, 150, 75, 
                     'lightgreen', 'lawngreen', 'white',
                     False, False, None)

INVENTORY_BUTTONS = [btn_shop, btn_back, btn_credits]

# Set Row and Column pixel numbers for uniform button placement
ROWS = [57, 192, 327, 462]
COLUMNS = [10, 145, 280, 415]

def item_slot(i, j):
    '''Create a plain button at grid position i, j
    
    Arguments:
    i, j : int : indicate pixel location for drawing button on display
    '''
    item_button = Button("", ROWS[i], COLUMNS[j], 125, 125, 'bisque2', 
                        'blanchedalmond', 'black',
                       True, True, Inventory.inspect_item)
    
    INVENTORY_BUTTONS.append(item_button)

# Iterate through all 16 grid positions to initialize inventory display
for j in range(len(COLUMNS)):
    for i in range(len(ROWS)):
         item_slot(i, j)




