from parent_classes.items import SMALL_ITEMS, small_items, full_items, LARGE_ITEMS
import pygame
import time


'''
File constructing the Player class, main actor
of our system. It contains their account/irl 
information as well as their in game info like
credits, inventory, etc. Most of our app processes
will happen as a result of the methods in this class
'''
pygame.init()
class Player:
    def __init__(self, email, password, username, pet):
        self.email: str = email
        self.password: str = password
        self.username: str = username 
        self.pet = pet
        self.credits: int = 50
        self.last_save: float = 0.0
        self.owned_items: list = []
        self.owned_quantities: list = []
        self.inventory: dict = {}  # {item type : quantity}
        self.current_filter = 'none'
        self.unconfirmed_item = None
        self.play_log = [25, 25]



#~~~~~~~~~~~~~~Attribute Getters~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    def get_email(self):
        return self.email

    def get_password(self):
        return self.password

    def get_username(self):
        return self.username 

    def get_pet(self):
        return self.pet

    def get_credits(self):
        return self.credits

    def get_save_time(self):
        return self.last_save

    def get_inventory(self):
        return self.inventory

    def get_items(self):
        return self.owned_items

    def get_quantities(self):
        return self.owned_quantities

    def get_current_filter(self):
        return self.current_filter

    def get_unconfirmed_item(self):
        return self.unconfirmed_item

    def get_play_log(self):
        return self.play_log

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

    def update_play_log(self, game):
        if game == 'bath_game':
            self.play_log[0] = 0
        if game == 'toy_catcher':
            self.play_log[1] = 0

    def increment_play_log(self):
        self.play_log[0] += 1
        self.play_log[1] += 1
    
    def set_filter(self, filter):
        self.current_filter = filter
        
    def update_credits(self, line_price):
        self.credits += line_price
    
    def update_items(self):
        self.owned_items = list(self.inventory.keys())

    def save_timestamp(self):
        self.last_save = time.time()
        print(f'Save Stamped {self.last_save}')

    def update_quantities(self):
        self.owned_quantities = list(self.inventory.values())

    def set_unconfirmed_item(self, new_product):
        self.unconfirmed_item = new_product

    def interact_pet(self, item):
        hunger_val = item.get_hunger_effect()
        hydration_val = item.get_hydration_effect()
        energy_val = item.get_energy_effect()
        self.pet.update_hunger(hunger_val)
        self.pet.update_hydration(hydration_val)
        self.pet.update_energy(energy_val)
        self.pet.update_mood()
    
    

    def equip_pet(self, wearable_item):
        '''
        method to equip pet with a new wearable item from a player's
        inventory (will end up calling the update_appearance)
        
        arguments
        pet :pet: object of pet type, this is the pet we are feeding
        wearable_item :wearable: the item we are equipping
        '''
        small_item_id = wearable_item.get_item_id()
        large_item = None
        for item in LARGE_ITEMS:
            if item.get_item_id() == small_item_id:
                large_item = item

        replaced_item = self.pet.update_outfit(large_item)
        if replaced_item is not None:
            small_replaced_item = self.convert_small(replaced_item)
            self.update_credits(small_replaced_item.get_cost())
            self.buy_item(small_replaced_item)

    def convert_small(self, item):
        big_item_id = item.get_item_id()
        small_item = None
        for item in SMALL_ITEMS:
            if item.get_item_id() == big_item_id:
                small_item = item

        return small_item
        





    def buy_item(self, shop_item):
        '''
        this method actually 'purchases' an in shop item which both
        - adds the item(s) to the player's inventory
        - properly adjusts the player's available credits to use

        If the player is trying to purchase a consumable item, the
        function requests a desired quantity to buy (limited)

        arguments
        current_credits :int: how many credits the player has to spend
        shop_item :str: the id of the item the player is trying to buy
        '''
        cost = shop_item.get_cost()
        name = shop_item.get_name()
        if cost > self.credits:
            print("You don't have enough money to buy this item!")
            
        else:
            #print(f"You've successfully Bought a {name}!")
            #print(f"{name} has been added to your inventory")
            self.credits -= cost
            if shop_item in self.inventory:
                self.inventory[shop_item] += 1
            else:
                self.inventory[shop_item] = 1
            self.update_items()
            self.update_quantities()




    def perform_task(self, task):
        '''
        this will be the function that player has going when they want
        to complete a task/in-app game (i.e game could be pong, or 
        maybe they have to clean up the pet's area)
        
        arguments
        task :task: the task the player is trying to complete. Must
                    be available to complete (not on cooldown)
                    
        '''
        pass





