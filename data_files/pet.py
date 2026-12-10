'''
This is the Pet file, a specific instance of an 
owned pet. This is DIFFERENT than our general pet_type
class that has general design elements/things for each 
pet (assuming there are some differences)

something like
from pets import pet_type
'''
class Pet:
    def __init__(self, name):
        self.name = name
        self.age: float = 0
        self.hunger_status: float = 0.75
        self.energy_status: float = 0.75
        self.hydration_status: float = 0.75
        self.clean_level: float = 1.0
        self.mood_status: float = ((self.clean_level + self.hunger_status + self.energy_status + self.hydration_status)/4)
        self.status_list = [self.hunger_status, self.hydration_status, self.mood_status, self.energy_status, self.clean_level]
        self.outfit = [None, None, None]
        self.current_animation = None #stand still
        

#~~~~~~~~~~~~~~Attribute Getters~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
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


    #these might get combined (e.g. self.appearance)
    def get_outfit(self):
        return self.outfit
    
    def get_footware(self):
        return self.footware
    def get_color(self):
        return self.color

    def get_current_animation(self):
        return self.current_animation

    #~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

    

    def update_hunger(self, value):
        self.hunger_status += value

        if self.hunger_status < 0:
            self.hunger_status = 0
        elif self.hunger_status > 1:
            self.hunger_status = 1

    def update_hydration(self, value):
        self.hydration_status += value

        if self.hydration_status < 0:
            self.hydration_status = 0
        elif self.hydration_status > 1:
            self.hydration_status = 1

    def update_energy(self, value):
        self.energy_status += value

        if self.energy_status < 0:
            self.energy_status = 0
        elif self.energy_status > 1:
            self.energy_status = 1

    def update_clean_level(self, value):
        self.clean_level += value
        
        if self.clean_level < 0:
            self.clean_level = 0
        elif self.clean_level > 1.0:
            self.clean_level = 1


    def update_mood(self):
        self.mood_status = ((self.clean_level + self.hunger_status + self.energy_status + self.hydration_status)/4)
        if self.mood_status > 1.0:
            self.mood_status = 1.0
        elif self.mood_status < 0.0:
            self.mood_status = 0.0

    def update_outfit(self, new_article):
        type = 'Collar'
        if 'Shirt' in new_article.get_name():
            type = 'Shirt'
        if 'Bracelet' in new_article.get_name():
            type = 'Bracelet'

        outfit_indexes = {'Shirt':0, 'Collar':1, 'Bracelet':2}
        current_outfit = self.get_outfit()
        index = outfit_indexes[type]
        replaced_item = current_outfit[index]
        self.outfit[index] = new_article


        
        return replaced_item
        