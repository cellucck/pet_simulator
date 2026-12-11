from scenes.scene import Scene
import pygame
import sys
from parent_classes.button import Button
from parent_classes.pet_sprite import PetSprite

SCREEN_WIDTH = 650
SCREEN_HEIGHT = 640

class UsageConfirmation(Scene):
    '''
    Construct UsageConfirmation class blueprint which allows the player
    to confirm if they would like to use/eqip an item for their pet
    '''
    def __init__(self, display, gameStateManager, pet, player,
                     button_list, saveloadmanager):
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
        self.buttons = button_list
        self.sprites_list = pygame.sprite.Group()
        self.item = None
        
    def run(self):
        '''Run UsageConfirmation game loop'''
        self.display.fill('lightgreen')
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_h:
                    self.gameStateManager.set_state('home')
            for button in self.buttons:
                button.update(event, self)

        # Detect change in unconfirmed item
        if self.item != self.player.get_unconfirmed_item():
            self.confirm_item()
        for button in self.buttons:
            button.draw(self.display)
        self.sprites_list.draw(self.display)

    def confirm_item(self):
        '''Draw self.item sprite in confirmation window'''
        self.sprites_list.empty()
        self.item = self.player.get_unconfirmed_item()
        image = pygame.image.load(self.item.get_image_path())
        new_sprite = PetSprite(image, image, image, 260, 250)
        self.sprites_list.add(new_sprite)
        
    def go_back(self):
        '''Switch game state to Inventory'''
        self.gameStateManager.set_state('inventory')

    def use_item(self):
        '''
        Check if item is a consumable or a wearable item
        calls corresponding player to functions to use/equip the item
        and update the player's inventory accordingly. Then switch
        games state back to Inventory
        '''
        # Check for wearable flag on item
        if self.item.get_type() is False:
            # If not wearable call interact (use)
            self.player.interact_pet(self.item)
        else:
            # If wearable call equip (equip/"wear")
            self.player.equip_pet(self.item)

        # Adjust the player's inventory to reflect the changes after an item is used
        current_inventory = self.player.get_inventory()
        current_inventory[self.item] -= 1
        if current_inventory[self.item] == 0:
            del current_inventory[self.item]
        self.player.update_items()
        self.player.update_quantities()
        self.gameStateManager.set_state('inventory')

## Rest of file initializes data that is imported into game_engine.py, and then
## is passed back into the UsageConfirmation class 

# Instantiate buttons
btn_window = Button("Would you like to use this item?", 120, 220, 400, 230, 
                    "azure1", "azure1", "black", True, True, None)
btn_no = Button("NO", 130, 400, 175, 40, 
                "firebrick3", "firebrick1", "white", False, False, UsageConfirmation.go_back)
btn_use = Button("USE", 330, 400, 175, 40,
                "darkolivegreen4", "darkolivegreen2", "white",
                False, False, UsageConfirmation.use_item)

UCONF_BUTTONS = [btn_window, btn_no, btn_use]