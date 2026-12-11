class Pet:
    '''
    Blueprint for Pet Object which will store all the data relating to a pet
    in game. Uncoupled from the PetSprite class which deals with the visual
    representation and features of the pet on our display.
    '''
    def __init__(self, name):
        '''Initialize Pet object with a name as input argument'''
        self.name = name
        self.age: float = 0
        self.hunger_status: float = 0.75
        self.energy_status: float = 0.75
        self.hydration_status: float = 0.75
        self.clean_level: float = 1.0
        self.mood_status: float = ((self.clean_level + self.hunger_status + self.energy_status + self.hydration_status)/4)
        self.status_list = [self.hunger_status, self.hydration_status, self.mood_status, self.energy_status, self.clean_level]
        self.outfit = [None, None, None]
        
    def get_name(self):
        return self.name

    def get_pet_type(self):
        return self.pet_type

    def get_age(self):
        return self.age

    def get_hunger(self):
        return self.hunger_status

    def get_mood(self):
        return self.mood_status

    def get_energy(self):
        return self.energy_status

    def get_hydration(self):
        return self.hydration_status

    def get_clean_level(self):
        return self.clean_level

    def get_statuses(self):
        return self.status_list

    def get_outfit(self):
        return self.outfit

    def update_hunger(self, value):
        '''
        Add passed argument 'value' to self.hunger_status 
        and keep in range [0, 1]
        '''
        self.hunger_status += value

        if self.hunger_status < 0:
            self.hunger_status = 0
        elif self.hunger_status > 1:
            self.hunger_status = 1

    def update_hydration(self, value):
        '''
        Add passed argument 'value' to self.hydration_status 
        and keep in range [0, 1]
        '''
        self.hydration_status += value

        if self.hydration_status < 0:
            self.hydration_status = 0
        elif self.hydration_status > 1:
            self.hydration_status = 1

    def update_energy(self, value):
        '''
        Add passed in 'value' argument to self.energy_status
        and keep within range [0, 1]
        '''
        self.energy_status += value

        if self.energy_status < 0:
            self.energy_status = 0
        elif self.energy_status > 1:
            self.energy_status = 1

    def update_clean_level(self, value):
        '''
        Add passed in 'value' argument to self.clean_level
        and keep within range [0, 1]
        '''
        self.clean_level += value
        
        if self.clean_level < 0:
            self.clean_level = 0
        elif self.clean_level > 1.0:
            self.clean_level = 1


    def update_mood(self):
        '''
        Updated self.mood_status by taking the average of all other
        pet status, and keep value within the range [0, 1]
        '''
        self.mood_status = ((self.clean_level + self.hunger_status + 
                             self.energy_status + self.hydration_status)/4)
        if self.mood_status > 1.0:
            self.mood_status = 1.0
        elif self.mood_status < 0.0:
            self.mood_status = 0.0

    def update_outfit(self, new_article):
        '''
        Take argument "new_article", find it's clothing type,
        and replace the relvent article slot in self.outfit. This
        helps maintain a consistent drawing order for outfit sprites
        so that they don't overlap incorrectly, and keeps the outfit
        limited to one item in each category at a time

        Arguments:
        new_article - an Item object
        '''
        # Assume type is 'Collar' unless conditional tree determines otherwise
        type = 'Collar'
        if 'Shirt' in new_article.get_name():
            type = 'Shirt'
        elif 'Bracelet' in new_article.get_name():
            type = 'Bracelet'

        outfit_indexes = {'Shirt':0, 'Collar':1, 'Bracelet':2}
        current_outfit = self.get_outfit()
        index = outfit_indexes[type]
        replaced_item = current_outfit[index]
        self.outfit[index] = new_article


        
        return replaced_item
        