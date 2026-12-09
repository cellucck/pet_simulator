import pygame
import sys
from inventory import Inventory, INVENTORY_BUTTONS
from shop import Shop, SHOP_BUTTONS, SHOP_SPRITES #MESSAGE_SPRITES
from home import Home, HOME_SPRITES, HOME_BUTTONS, BACKGROUND
from pet import Pet
from player import Player
from items import SMALL_ITEMS
from purchase_conf import PurchaseConfirmation, CONF_BUTTONS
from usage_conf import UsageConfirmation, UCONF_BUTTONS
from SaveLoadManager import SaveLoadSystem
from cant_buy import CantBuy, CANTBUY_BUTTONS
from bought_noti import DidBuy, DIDBUY_BUTTONS
from minigame_menu import MinigameMenu, MINIGAME_MENU_BUTTONS

import time
from minigames.toy_catcher import ToyCatcher




SCREEN_WIDTH = 650
SCREEN_HEIGHT = 640
FPS = 60

class Game:
    def __init__(self, player, saveloadmanager):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()
        self.current_login_time = time.time()
        self.player = player
        self.pet = self.player.get_pet()
        self.gameStateManager = GameStateManager('home')
        self.SaveLoadManager = saveloadmanager
        self.home = Home(self.screen, self.gameStateManager, self.pet,
                         self.player, BACKGROUND, self.current_login_time,
                         HOME_BUTTONS, HOME_SPRITES, self.SaveLoadManager)
        self.inventory = Inventory(self.screen, self.gameStateManager, self.pet, 
                                   self.player, INVENTORY_BUTTONS, self.SaveLoadManager)
        self.shop = Shop(self.screen, self.gameStateManager, self.pet, self.player,
                         None, SHOP_BUTTONS, SHOP_SPRITES, SMALL_ITEMS, self.SaveLoadManager)
        self.purchase_confirmation = PurchaseConfirmation(self.screen, self.gameStateManager, 
                                                          self.pet, self.player, CONF_BUTTONS,
                                                          self.SaveLoadManager)
        self.usage_confirmation = UsageConfirmation(self.screen, self.gameStateManager, self.pet,
                                                    self.player, UCONF_BUTTONS,
                                                    self.SaveLoadManager)
        self.cant_buy = CantBuy(self.screen, self.gameStateManager, self.pet, self.player,
                                self.SaveLoadManager, CANTBUY_BUTTONS)
        self.did_buy = DidBuy(self.screen, self.gameStateManager, self.pet, self.player,
                              self.SaveLoadManager, DIDBUY_BUTTONS)
        self.minigame_menu = MinigameMenu(self.screen, self.gameStateManager, self.pet, self.player,
                                          MINIGAME_MENU_BUTTONS, self.SaveLoadManager)
        self.toy_catcher = ToyCatcher(self.gameStateManager)
        self.states = {'home':self.home, 'inventory':self.inventory,
                       'shop':self.shop,
                       'purchase':self.purchase_confirmation, 
                       'usage':self.usage_confirmation,
                       'broke':self.cant_buy, 
                       'did_buy':self.did_buy,
                       'toy_catcher':self.toy_catcher,
                       'minigame_menu':self.minigame_menu
                       }



    def run(self):

        while True:
            if self.gameStateManager.get_state() != 'toy_catcher':
                self.states[self.gameStateManager.get_state()].run()
            else:
                points = self.states[self.gameStateManager.get_state()].run()
                self.player.update_credits(points)
            pygame.display.update()

            #now = pygame.time.get_ticks()
            #if now - last_update >= update_delay:
            #    update_values = [5, 10, 20]
            #    hunger_val = self.pet.get_hunger()
            #    hyration_val = self.pet.get_hyration()
            #    energy_val = self.pet.get_energy()

            #    self.pet.update_status()
                
            self.clock.tick(FPS)



            
            


class GameStateManager:
    def __init__(self, current_state):
        self.current_state = current_state
        self.state_stack = [current_state]

    def get_state(self):
        return self.current_state

    def set_state(self, new_state):
        dont_stack= ['purchase', 'usage', 'did_buy', 'broke']
        if new_state not in self.state_stack:
            if new_state not in dont_stack:
                self.state_stack.append(new_state)
        self.current_state = new_state

    def go_back(self):
        print(self.state_stack)
        self.state_stack.pop()
        print(self.state_stack)
        self.set_state(self.state_stack[-1])





if __name__ == "__main__":
    SaveLoadManager = SaveLoadSystem(".save", "save_data")
    new_buddy = Pet('friend')
    user1 = Player('krcellucci@gmail.com', '123abc', 'krcellucci',
                   new_buddy)

    saved_user = SaveLoadManager.load_game_data(["player"], [Player('krcellucci@gmail.com', '123abc', 'krcellucci',
                   new_buddy)])
    game = Game(saved_user, SaveLoadManager)


    game.run()

