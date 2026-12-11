from parent_classes.items import SMALL_ITEMS, LARGE_ITEMS
import pygame
import time

pygame.init()

class Player:
    '''
    Blueprint for Player object which holds most of the game data 
    for any given individual user. Instantianted on a fresh game start
    and used to store all the data that goes into any save files created
    and reload any of the saved data
    '''
    def __init__(self, email, password, username, pet):
        '''
        Initialize Player object with email, password, username, and pet.
        (Email and username not implemented in this build of the project)
        
        Arguments --
        username: str : passed in username on first game run
        pet: Pet: pet object that is first initialized and then passed
        '''
        self.email: str = email
        self.password: str = password
        self.username: str = username 
        self.pet = pet
        self.credits: int = 50
        self.last_save: float = 0.0
        self.owned_items: list = []
        self.owned_quantities: list = []
        self.inventory: dict = {}    # {item type : quantity}
        self.current_filter = 'none' # Used for inventory filtering
        self.unconfirmed_item = None # Used for purchase/usage confirmation
        self.play_log = [25, 25]     # Tracks play history for minigame cooldown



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
        '''Return the full player.inventory dictionary'''
        return self.inventory

    def get_items(self):
        '''Return only the items in inventory'''
        return self.owned_items

    def get_quantities(self):
        '''Return only the amounts of items in inventory'''
        return self.owned_quantities

    def get_current_filter(self):
        return self.current_filter

    def get_unconfirmed_item(self):
        return self.unconfirmed_item

    def get_play_log(self):
        return self.play_log

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

    def update_play_log(self, minigame):
        '''Reset the cooldown counter for arg: minigame to 0'''
        if minigame == 'bath_game':
            self.play_log[0] = 0
        elif minigame == 'toy_catcher':
            self.play_log[1] = 0

        return 0

    def increment_play_log(self):
        '''Increment the cooldown counter for both minigames'''
        self.play_log[0] += 1
        self.play_log[1] += 1
    
    def set_filter(self, filter):
        '''Adjust inventory filter to display relevant items'''
        self.current_filter = filter
        
    def update_credits(self, line_price):
        '''Add line_price (int) to self.credits'''
        self.credits += line_price
    
    def update_items(self):
        '''Update self.owned_items (list of inventory without quantities)'''
        self.owned_items = list(self.inventory.keys())
        
    def update_quantities(self):
        '''Updated self.owned_quantities (list of only quantities of items)'''    
        self.owned_quantities = list(self.inventory.values())

    def save_timestamp(self):
        '''Mark time when game is saved. Used when a new login is detected'''
        self.last_save = time.time()
        print(f'Save Stamped {self.last_save}')

    def set_unconfirmed_item(self, new_product):
        '''Set temp variable self.unconfirmed_item to new_product'''
        self.unconfirmed_item = new_product

    def interact_pet(self, item):
        '''Update self.pet's status with an item's stored effect'''
        hunger_val = item.get_hunger_effect()
        hydration_val = item.get_hydration_effect()
        energy_val = item.get_energy_effect()
        self.pet.update_hunger(hunger_val)
        self.pet.update_hydration(hydration_val)
        self.pet.update_energy(energy_val)
        self.pet.update_mood()
    
    def equip_pet(self, wearable_item):
        '''
        Equip pet with a new wearable item from a player's
        inventory by calling update_outfit(). Then add the 
        replaced item (if anything is replaced) back into the
        player's inventory
        
        Arugments:
        wearable_item :wearable: the item we are equipping
        '''
        # Find the equivalent large item to the small_item 
        # that has been purchased
        small_item_id = wearable_item.get_item_id()
        large_item = None
        for item in LARGE_ITEMS:
            if item.get_item_id() == small_item_id:
                large_item = item

        # Handle returned item that gets swapped out
        replaced_item = self.pet.update_outfit(large_item)

        # If an item got replaced, then add that item back into the
        # inventory using buy_item but adjusting credits
        if replaced_item is not None:
            small_replaced_item = self.convert_small(replaced_item)
            self.update_credits(small_replaced_item.get_cost())
            self.buy_item(small_replaced_item)

    def convert_small(self, item):
        '''
        Items are stored in two lists, one for display in home.py (LARGE_ITEMS)
        and the other for display in shop.py and inventory.py. (SMALL_ITEMS)
        This method takes the large version of an item and returns 
        it's counter part from the small_items

        Arguments:
        item : item: item object from LARGE_ITEMS list
        '''
        big_item_id = item.get_item_id()
        small_item = None
        for item in SMALL_ITEMS:
            if item.get_item_id() == big_item_id:
                small_item = item

        return small_item
        
    def buy_item(self, shop_item):
        '''
        "Purchase" a shop item by doing the following:
        - adds the item(s) to the player's inventory
        - properly adjusts the player's available credits to use.
        
        *Checking for sufficient credits happens within Shop class 
        upon item inspection, so the error checking in this method
        is redundant for safety.

        Arguments:
        shop_item :str: the id of the item the player is trying to buy
        '''
        cost = shop_item.get_cost()
        if cost > self.get_credits():
            print("You don't have enough money to buy this item!")
            
        else:
            # Subtract cost from player credits
            self.credits -= cost

            # Check if item is already in inventory
            if shop_item in self.inventory:
                # If yes, increment quantity by 1
                self.inventory[shop_item] += 1
            else:
                # If no, create a new key, value pair in dict
                self.inventory[shop_item] = 1

            # Update item and quantity lists to match change
            self.update_items()
            self.update_quantities()








