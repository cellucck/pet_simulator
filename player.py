from items import SMALL_ITEMS, small_items, full_items, LARGE_ITEMS
import pygame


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
        self.owned_items: list = []
        self.owned_quantities: list = []
        self.inventory: dict = {}  # {item type : quantity}
        self.unconfirmed_item = None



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

    def get_inventory(self):
        return self.inventory

    def get_items(self):
        return self.owned_items

    def get_quantities(self):
        return self.owned_quantities

    def get_unconfirmed_item(self):
        return self.unconfirmed_item

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

    def update_items(self):
        self.owned_items = list(self.inventory.keys())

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
        if item.get_type() == True:
            self.equip_pet(item)
    
    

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

        self.pet.update_outfit(large_item)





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
            print(f"You've successfully Bought a {name}!")
            print(f"{name} has been added to your inventory")
            self.credits -= cost
            if shop_item in self.inventory:
                self.inventory[shop_item] += 1
            else:
                self.inventory[shop_item] = 1
            self.update_items()
            self.update_quantities()

        for item in self.inventory:
            print(f'{item.get_name()} : {self.inventory[item]}')

       

    def create_goal(self):
        '''
        this method prompts the user for all the needed information
        that we will use to classify the goal

        returns
        goal :self-care goal:
        '''
        pass

    def log_goal(self, goal):
        '''
        user selects a goal to update and enters their progress update
        - how much has been completed (quanttitative goals)
        - mark complete (quantitative and yes/no goals)

        method confirms the entry validity and then updates accordingly

        arguments
        goal :goal: the goal we want to update

        returns
        none (for now)
        '''
        pass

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





