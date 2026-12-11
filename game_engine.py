import pygame
import time
from scenes.inventory import Inventory, INVENTORY_BUTTONS
from scenes.shop import Shop, SHOP_BUTTONS, SHOP_SPRITES
from scenes.home import Home, HOME_SPRITES, HOME_BUTTONS, BACKGROUND
from data_files.pet import Pet
from data_files.player import Player
from parent_classes.items import SMALL_ITEMS
from scenes.purchase_conf import PurchaseConfirmation, CONF_BUTTONS
from scenes.usage_conf import UsageConfirmation, UCONF_BUTTONS
from data_files.SaveLoadManager import SaveLoadSystem
from scenes.cant_buy import CantBuy, CANTBUY_BUTTONS
from scenes.bought_noti import DidBuy, DIDBUY_BUTTONS
from scenes.minigame_menu import MinigameMenu, MINIGAME_MENU_BUTTONS, IMAGE_SPRITES
from minigames.toy_catcher import ToyCatcher
from minigames.bath_minigame import BathGame

SCREEN_WIDTH = 650
SCREEN_HEIGHT = 640
FPS = 60


class Game:
    '''
    Construct main Game class. Intialize all the needed data for the game
    and runs a main game loop that can switch between game states
    '''
    def __init__(self, player, saveloadmanager):
        '''
        Initialize Game class
        
        Arguments:
        player: Player : player object that contains user info and Pet object
        saveloadmanager: SaveLoadManager : save system for writing/reading
        game saves
        '''
        pygame.init()
        pygame.display.set_caption('Pet Simulator')
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()
        self.current_login_time = time.time()
        self.player = player
        self.pet = self.player.get_pet()

        # Initialize gameStateManager with starting state as home
        self.gameStateManager = GameStateManager('home')
        self.SaveLoadManager = saveloadmanager

        # Initialize all games states with needed argument values
        self.home = Home(self.screen, self.gameStateManager, self.pet,
                         self.player, BACKGROUND, self.current_login_time,
                         HOME_BUTTONS, HOME_SPRITES, self.SaveLoadManager)
        self.inventory = Inventory(self.screen, self.gameStateManager, self.pet, 
                                   self.player, INVENTORY_BUTTONS,
                                   self.SaveLoadManager)
        self.shop = Shop(self.screen, self.gameStateManager, self.pet,
                         self.player, None, SHOP_BUTTONS, SHOP_SPRITES,
                         SMALL_ITEMS, self.SaveLoadManager)
        self.purchase_confirmation = PurchaseConfirmation(
                    self.screen, self.gameStateManager, 
                    self.pet, self.player, CONF_BUTTONS,
                    self.SaveLoadManager)
        self.usage_confirmation = UsageConfirmation(
                    self.screen, self.gameStateManager, self.pet,
                    self.player, UCONF_BUTTONS,
                    self.SaveLoadManager)
        self.cant_buy = CantBuy(self.screen, self.gameStateManager,
                                self.pet, self.player,
                                self.SaveLoadManager, CANTBUY_BUTTONS)
        self.did_buy = DidBuy(self.screen, self.gameStateManager, self.pet, 
                              self.player,self.SaveLoadManager, DIDBUY_BUTTONS)
        self.minigame_menu = MinigameMenu(self.screen, self.gameStateManager,
                                          self.pet, self.player,
                                          MINIGAME_MENU_BUTTONS, 
                                          IMAGE_SPRITES, self.SaveLoadManager)
        self.toy_catcher = ToyCatcher(self.gameStateManager)
        self.bath_game = BathGame(self.gameStateManager)

        # Create state dictionary for gameStateManager to access
        self.states = {'home' : self.home, 'inventory': self.inventory,
                       'shop' : self.shop,
                       'purchase' : self.purchase_confirmation,
                       'usage' : self.usage_confirmation,
                       'broke' : self.cant_buy,
                       'did_buy' : self.did_buy,
                       'toy_catcher' : self.toy_catcher,
                       'minigame_menu' : self.minigame_menu,
                       'bath_game' : self.bath_game}
        
        # Start a counter (used for game cooldowns)
        self.counter = 0

    def run(self):
        '''Run main game loop (switch between active states)'''
        while True:
            # Detect if a minigame is being played to handle returns
            if self.gameStateManager.get_state() == 'toy_catcher':
                # Run and handle toy_catcher return
                points = self.states[self.gameStateManager.get_state()].run()

                # Divide points from game by 2 and add as credits to player
                self.player.update_credits(points // 2)
            elif self.gameStateManager.get_state() == 'bath_game':
                # Run bath game and set pet clean to 1.0 (full)
                self.states[self.gameStateManager.get_state()].run()
                self.pet.update_clean_level(1.0)
            else:
                # Any non-minigame states have no return to be handled
                self.states[self.gameStateManager.get_state()].run()

            # Increment counter
            self.counter += 1
            # Incremement play log every 125 clicks (minigame cooldown)
            if self.counter % 125 == 1:
                self.player.increment_play_log()

            pygame.display.update()
                
            self.clock.tick(FPS)


class GameStateManager:
    '''Create GameStateManager class to handle scene switching'''
    def __init__(self, current_state):
        '''Initialize GameStatemanager with starting state (home)
        
        Arguments:
        current_state : str : all states in this class are string, 
        converted into actual scene class objects in main Game class
        '''
        self.current_state = current_state

        # Store states in a stack data structure, for "Back" functionality
        self.state_stack = [current_state]

    def get_state(self):
        return self.current_state

    def set_state(self, new_state):
        '''
        Add new_state to state_stack (if applicable)
        and change current_state to new_state. Do not add if 
        state is on the dont_stack list, or if it is already
        somewhere on the stack. 
        
        Arguments
        new_state: str: input string that correlates to the Game
        state dictionary
        '''
        # These scenes cause issues with go_back() if stacked
        dont_stack= ['purchase', 'usage', 'did_buy']
        if new_state not in self.state_stack:
            if new_state not in dont_stack:
                self.state_stack.append(new_state)
        self.current_state = new_state

    def go_back(self):
        '''
        Remove top state from stack and set state to
        the next element on top of the stack
        '''
        self.state_stack.pop()
        self.set_state(self.state_stack[-1])


if __name__ == "__main__":
    SaveLoadManager = SaveLoadSystem(".save", "save_data")
    new_buddy = Pet('friend')

    saved_user = SaveLoadManager.load_game_data(
        ["player"], [Player('joesmith@gmail.com', '123abc', 'smithjoe',
        new_buddy)])
    game = Game(saved_user, SaveLoadManager)

    game.run()