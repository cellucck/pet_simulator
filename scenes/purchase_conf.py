from scenes.scene import Scene
import pygame
import sys
from parent_classes.button import Button
from parent_classes.pet_sprite import PetSprite

SCREEN_WIDTH = 650
SCREEN_HEIGHT = 640

class PurchaseConfirmation(Scene):
    '''
    Construct PurchaseConfirmation class blueprint which allows the player
    to confirm if they would like to buy an item from the shop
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
        '''Run PurchaseConfirmation game loop'''
        self.display.fill('lightgreen')
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            for button in self.buttons:
                button.update(event, self)

        # Only call confirm_item() when change in item conf detected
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
        '''Go back to most recent scene (shop)'''
        self.gameStateManager.go_back()

    def buy_item(self):
        '''
        Call player.buy_item function on the unconfirmed item
        and switch game state to did_buy state for a visual 
        confirmation that the item has been purchased
        '''
        purchase_item = self.player.get_unconfirmed_item()
        self.player.buy_item(purchase_item)
        self.gameStateManager.set_state('did_buy')

## Rest of file initializes data that is imported into game_engine.py, and then
## is passed back into the PurchaseConfirmation class 

# Instantiate buttons
btn_window = Button("Would you like to buy this item?", 120, 220, 400, 230, 
                    "azure1", "azure1", "black", True, True, None)
btn_no = Button("NO", 130, 400, 175, 40, 
                "firebrick3", "firebrick1", "white", False, False, PurchaseConfirmation.go_back)
btn_purchase = Button("PURCHASE", 330, 400, 175, 40,
                "darkolivegreen4", "darkolivegreen2", "white",
                False, False, PurchaseConfirmation.buy_item)

CONF_BUTTONS = [btn_window, btn_no, btn_purchase]