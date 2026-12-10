import pygame
'''
Item Dictionaries with the following format:
{'item_id':(display_name, price, hunger_effect, hyd_effect, energy_effect, wearable?, filter
            image_path)}
'''

# Used when displaying items in home.py display, full size
full_items = {
    'fft':("French Toast", 4, .15, -0.05, 0.1, False, 'food',
           'assets/Food sprites/French toast.png'),
    'fs':("Sandwich", 4, .25, -.08, 0.2, False, 'food',
           'assets/Food sprites/Food sandwich.png'), 
    'fsal':("Salad", 3, .2, -0.03, 0.12, False, 'food',
            'assets/Food sprites/Salad.png'),
    'lemonade':('Lemonade', 2, .01, .2, 0.08, False, 'drink',
                'assets/Food sprites/Lemonade.png'),
    'parfait':('Parfait', 3, .08, 0.3, 0.1, False, 'drink',
               'assets/Food sprites/Food parfait.png'),
    'cola':('Cola', 3, .01, .2, .4, False, 'drink',
            'assets/Food sprites/Cola.png'),
    'pie':('Pie', 5, 0.2, -0.1, .12, False, 'food',
           'assets/Food sprites/Food pie.png'),
    'brac':("Bracelet", 4, 0, 0, 0, True, 'Clothes',
            'assets/Clothes sprites/Bracelet.png'),
    'horn_decs':('Horn Decorations', 7, 0, 0, 0, True, 'Clothes',
                 'assets/Clothes sprites/Horn decorations .png'),
    'pink_col':('Pink Collar', 5, 0, 0, 0, True, 'Clothes',
                'assets/Clothes sprites/Pink collar.png'),
    'purp_col':('Purple Collar', 5, 0, 0, 0, True, 'Clothes',
                'assets/Clothes sprites/Purple collar.png'),
    'red_col':('Red Collar', 5, 0, 0, 0, True, 'Clothes',
               'assets/Clothes sprites/Red collar.png'),
    'yellow_col':('Yellow Collar', 5, 0, 0, 0, True, 'Clothes',
                  'assets/Clothes sprites/Yellow collar.png'),
    'spiked_col':('Spiked Collar', 8, 0, 0, 0, True, 'Clothes',
                  'assets/Clothes sprites/Spiked collar.png'),
    'T_breath':('Breath Shirt', 10, 0, 0, 0, True, 'Clothes',
                'assets/Clothes sprites/Shirt breath.png'),
    'T_moon':('Moon Shirt', 10, 0, 0, 0, True, 'Clothes',
              'assets/Clothes sprites/Shirt moon.png'),
    'T_star':('Star Shirt', 10, 0, 0, 0, True, 'Clothes',
              'assets/Clothes sprites/Shirt star.png'),     
    #'toy_dog':('Toy Dog', 8, 0, 0, 0, True, 'toy',
    #           'assets/Toys/Toy_dog.png'),
    #'toy_hedgehog':('Toy Hedgehog', 10, 0, 0, 0, True, 'toy',
    #                'assets/Toys/Toy_hedgehog.png'),
    #'toy_rope':('Toy Rope', 6, 0, 0, 0, True, 'toy',
    #            'assets/Toys/Toy_rope.png')
    }

# Used when displaying the items in shop.py and inventory.py, small vis
small_items = {
    'fft':("French Toast", 4, .15, -0.05, 0.1, False, 'food',
               'assets/125x125_sprites/resized food/food french toast small.png'),
    'fs':("Sandwich", 4, .25, -.08, 0.2, False,  'food',
            'assets/125x125_sprites/resized food/food sandwich small.png'),
    'fsal':("Salad", 3, .2, -0.03, 0.12, False, 'food', 
            'assets/125x125_sprites/resized food/salad small.png'),
    'lemonade':('Lemonade', 2, .01, .4, 0.08, False, 'drink', 
                'assets/125x125_sprites/resized food/lemonade small.png'),
    'parfait':('Parfait', 3, .08, 0.2, 0.1, False, 'drink',
                'assets/125x125_sprites/resized food/food parfait small.png'),
    'cola':('Cola', 3, .01, .2, .3, False, 'drink',
            'assets/125x125_sprites/resized food/cola small.png'),
    'pie':('Pie', 5, 0.2, -0.1, .12, False, 'food',
            'assets/125x125_sprites/resized food/Food pie small.png'),
    'brac':("Bracelet", 4, 0, 0, 0, True, 'Clothes',
            'assets/125x125_sprites/resized clothes + accessories/bracelet_small.png'),
    'horn_decs':('Horn Decorations', 7, 0, 0, 0, True, 'Clothes',
                    'assets/125x125_sprites/resized clothes + accessories/Horn_decorations__cropped.png'),
    'pink_col':('Pink Collar', 5, 0, 0, 0, True, 'Clothes',
                'assets/125x125_sprites/resized clothes + accessories/Pink collar (1).png'),
    'purp_col':('Purple Collar', 5, 0, 0, 0, True, 'Clothes',
                'assets/125x125_sprites/resized clothes + accessories/Purple collar (1).png'),
    'red_col':('Red Collar', 5, 0, 0, 0, True, 'Clothes',
                'assets/125x125_sprites/resized clothes + accessories/Red collar (1).png'),
    'yellow_col':('Yellow Collar', 5, 0, 0, 0, True, 'Clothes',
                    'assets/125x125_sprites/resized clothes + accessories/Yellow collar (1).png'),
    'spiked_col':('Spiked Collar', 8, 0, 0, 0, True, 'Clothes',
                    'assets/125x125_sprites/resized clothes + accessories/Spiked collar (1).png'),
    'T_breath':('Breath Shirt', 10, 0, 0, 0, True, 'Clothes',
                'assets/125x125_sprites/resized clothes + accessories/Icon shirt breath (1).png'),
    'T_moon':('Moon Shirt', 10, 0, 0, 0, True, 'Clothes',
                'assets/125x125_sprites/resized clothes + accessories/Icon shirt moon (1).png'),
    'T_star':('Star Shirt', 10, 0, 0, 0, True, 'Clothes',
                'assets/125x125_sprites/resized clothes + accessories/Icon shirt star (1).png'),     
    #'toy_dog':('Toy Dog', 8, 0, 0, 0, True, 'toy',
    #            'assets/125x125_sprites/Resized toys/Toy_dog_cropped.png'),
    #'toy_hedgehog':('Toy Hedgehog', 10, 0, 0, 0, True, 'toy',
    #                'assets/125x125_sprites/Resized toys/Toy_hedgehog_cropped.png'),
    #'toy_rope':('Toy Rope', 6, 0, 0, 0, True, 'toy',
    #            'assets/125x125_sprites/Resized toys/Toy_rope_cropped.png')
    }

pygame.init()
class Item:
    '''
    Item object blueprint that uses the information from item
    dictionaries to create an item data type that has easily 
    retrievable data including status effects, category flags, 
    and the image path
    '''
    def __init__(self, item_id, name, cost,
                 hunger_effect, hydration_effect, energy_effect,
                 wearable, filter, image_path):
        '''
        Initialize item object

        Arguements:
        item_id : str : key in item dictionaries
        name : str : standard english name of item
        cost : int : credit cost to purcase an item
        hunger_effect : float : decimal value to modifify status
        hydration_effect : float : decimal value to modifify status
        energy_effect : float : decimal value to modifify status
        wearable : bool : True if item is apparel, false if consumable
        filter : str : designates the use of an item for inventory filtering
        image_path : str : points to image file path in project file tree
        '''
        self.item_id = item_id
        self.name = name
        self.cost = cost
        self.hunger_effect = hunger_effect
        self.hydration_effect = hydration_effect
        self.energy_effect = energy_effect
        self.wearable: bool = wearable
        self.filter = filter
        self.image_path = image_path

    def get_item_id(self):
        return self.item_id

    def get_name(self):
        return self.name

    def get_cost(self):
        return self.cost

    def get_hunger_effect(self):
        return self.hunger_effect

    def get_hydration_effect(self):
        return self.hydration_effect

    def get_energy_effect(self):
        return self.energy_effect

    def get_type(self):
        return self.wearable

    def get_filter(self):
        return self.filter

    def get_image_path(self):
        return self.image_path

# Initialize lists of items to pass to game_engine.py
SMALL_ITEMS = []
LARGE_ITEMS = []
index1 = 0

# For large and small items, iterate through dict and create Item objects
for i in small_items:
    values = list(small_items.values())[index1]
    SMALL_ITEMS.append(Item(i, values[0], values[1], values[2], values[3],
                    values[4], values[5], values[6], values[7]))
    index1 += 1

index2 = 0
for i in full_items:
    values = list(full_items.values())[index2]
    LARGE_ITEMS.append(Item(i, values[0], values[1], values[2], values[3],
                    values[4], values[5], values[6], values[7]))
    index2 += 1




