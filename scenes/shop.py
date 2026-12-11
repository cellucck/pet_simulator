from scenes.scene import Scene
import pygame
import sys
from parent_classes.button import Button
from parent_classes.pet_sprite import PetSprite
import random


SCREEN_WIDTH = 650
SCREEN_HEIGHT = 640


class Shop(Scene):
    def __init__(self, display, gameStateManager, pet, player,
                 background, button_list, perm_sprites, items, saveloadmanager):
        '''
        Initialize Shop class with passed arguments already initialzed in game_engine.py

        Arguments:
        display : pygame.screen : main display for the program
        gameStateManager : gameStateManager : manages switching between game scenes
        pet: Pet : Pet object that contains all the pet data
        player: Player : Player object that contains all user data
        background: image: Background image for the shop
        button_list : list : list of all buttons for Inventory display
        perm_sprites : sprite.Group: static sprites for shop display
        items : list : items to get displayed in shop window
        saveloadmanager : saveLoadManager : object write save data to save files
        '''
        super().__init__(display, gameStateManager, pet, player, saveloadmanager)
        self.buttons = button_list
        self.permanent_sprites = perm_sprites
        self.background = background

        # Initializing Item Locations for display in the shop
        self.columns = [SCREEN_HEIGHT - 270, SCREEN_HEIGHT - 135]
        self.rows = [47, 187, 327, 467]
        self.item_slots = {
            1:(self.rows[0], self.columns[0]), 2:(self.rows[1], self.columns[0]),
            3:(self.rows[2], self.columns[0]), 4:(self.rows[3], self.columns[0]),
            5:(self.rows[0], self.columns[1]), 6:(self.rows[1], self.columns[1]),
            7:(self.rows[2], self.columns[1]), 8:(self.rows[3], self.columns[1]),                                         
        }

        # From __init__ arg, all items that we have loaded into the items.py dict
        self.items = items
        self.products = []

        ## RANDOM SHOP SELECITON AND PLACEMENT
        # Randomly pick 8 indexes to select items to display in the shop
        self.item_selections = random.sample(range(0, len(self.items)), 8)
        for i in range(len(self.item_selections)):
            self.products.append(self.items[self.item_selections[i]])

        # Randomly pick 8 indexes that correspond to the self.item_slots locations
        self.item_assignments = random.sample(range(1, 9), 8)
        self.item_sprites = pygame.sprite.Group()

        # Draw item sprites once selection have been made
        for i in range(len(self.products)):
            new_size = (100, 100)
            item = self.products[i]
            image = pygame.image.load(item.get_image_path())
            scaled_image = pygame.transform.scale(image, new_size)
            location = self.item_assignments[i]
            x = self.item_slots[location][0]
            y = self.item_slots[location][1]
            self.buttons[i+2] = Button(f"${item.get_cost():.2f}", 
                                       x, y, 125, 125, 
                                     'bisque2','blanchedalmond', 'black', 
                                     True, True, Shop.inspect_item)
            new_sprite = PetSprite(scaled_image, scaled_image, scaled_image, x+15, y+25)
            self.item_sprites.add(new_sprite)

    
    def run(self):
        '''Run Shop game loop'''
        self.display.fill('lightgreen')
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            for button in self.buttons:
                button.update(event, self)
            
        self.permanent_sprites.draw(self.display)
        self.update_credits()
        for button in self.buttons:
            button.draw(self.display)
        
        self.item_sprites.draw(self.display)

        pygame.display.flip()

    def go_back(self):
        '''Switch to most recent game state'''
        self.gameStateManager.go_back()

    def quit_game(self):
        pygame.quit()
        sys.exit()

    def inspect_item(self):
        '''
        Determine item that gets clicked by user interaction
        and attempt to switch game state to confirmation purcase
        (if user can't afford then handle that occurence)
        '''
        mouse_pos = pygame.mouse.get_pos()
        for i in range(2, len(self.buttons)):
            # Set button and product in that item slot
            button = self.buttons[i]
            product = self.products[i-2]

            # Execute if the the item is where the mouse pos is
            if button.rect.collidepoint(mouse_pos):
                if product.get_cost() > self.player.get_credits():
                    # Switch scene to denial state if item is too expensive
                    self.gameStateManager.set_state('broke')
                else:
                    # Otherwise switch to purchase confirmation state
                    self.player.set_unconfirmed_item(product)
                    self.gameStateManager.set_state('purchase')

        
        
    def update_credits(self):
        '''Update credit button to reflect current player credit data'''
        self.buttons[1] = Button(f"Credits: {self.player.get_credits()}", 440, 15, 200, 50,
                     "cadetblue3", "cadetblue3", "white", False, False, None)

## Rest of file initializes data that is imported into game_engine.py, and then
## is passed back into the Shop class 

# Instantiate buttons and store buttons   
btn_back = Button("Back", 12, 15, 200, 50,
                "brown3", "brown2","cornsilk",
                False, False, Shop.go_back)
btn_credits = Button("Credits: [Data]", 440, 15, 200, 50,
                     "cadetblue3", "cadetblue3", "cornsilk",
                     False, False, None)

SHOP_BUTTONS = [btn_back, btn_credits]

def create_item_slots(i, j):
    '''
    Create button at shop grid location i, j and 
    append to SHOP_BUTTONS list
    '''
    item_button = Button("Price: []", ROWS[i], COLUMNS[j], 125, 125, 
                         'bisque2','blanchedalmond', 'black', 
                         True, True, Shop.inspect_item)
    SHOP_BUTTONS.append(item_button)

# Create grid for item slots in shop display
COLUMNS = [SCREEN_HEIGHT - 270, SCREEN_HEIGHT - 135]
ROWS = [47, 187, 327, 467]

for i in range(len(ROWS)):
    for j in range(len(COLUMNS)):
        create_item_slots(i, j)

# Load in Shop Images
shop_panel_image = pygame.image.load(
    'assets/Shop.png')

merchant_image = pygame.image.load(
    'assets/merchant_sprites/Merchant_openeye_openmouth.png')

merchant_hover_image = pygame.image.load(
    'assets/merchant_sprites/Merchant closedeye_closedmouth.png')

wallpaper_image = pygame.image.load(
    'assets/merchant_sprites/Merchant wallpaper.png')

desk_image = pygame.image.load(
    'assets/merchant_sprites/Merchant desk.png')

# Turn images into sprites and add to SHOP_SPRITES Group
shop_panel = PetSprite(shop_panel_image, shop_panel_image, shop_panel_image, 0, 90)
merchant_sprite = PetSprite(merchant_image, merchant_image, merchant_hover_image, 75, 10)
wallpaper_sprite = PetSprite(wallpaper_image, wallpaper_image, wallpaper_image, 0, 0)
desk_sprite = PetSprite(desk_image, desk_image, desk_image, 0, -175)


SHOP_SPRITES = pygame.sprite.Group()
SHOP_SPRITES.add(wallpaper_sprite)
SHOP_SPRITES.add(merchant_sprite)
SHOP_SPRITES.add(shop_panel)
SHOP_SPRITES.add(desk_sprite)

