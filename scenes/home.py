from scenes.scene import Scene
import pygame
import sys
from parent_classes.pet_sprite import PetSprite
from parent_classes.button import Button


SCREEN_WIDTH = 650
SCREEN_HEIGHT = 640


class Home(Scene):
    '''
    Create Home class for main game scene/state. Acts as launch screen
    upon opening the program and houses navigation interactions to get 
    to the other features/screens of the game
    '''
    def __init__(self, display, gameStateManager, pet, 
                 player, background, login_time, button_list, sprites_list,
                 saveloadmanager):
        '''
        Initialize Home class with passed arguments already initialzed in game_engine.py
        
        Arguments:
        display : pygame.screen : main display for the program
        gameStateManager : gameStateManager : manages switching between game scenes
        pet: Pet : Pet object that contains all the pet data
        player: Player : Player object that contains all user data
        background: image : base background
        login_time : time : time of game startup
        button_list : list : list of all buttons for Home display
        sprites_list : pygame.sprite.Group : all static sprites for home  display
        saveloadmanager : saveLoadManager : object write save data to save files
        '''
        super().__init__(display, gameStateManager, pet, player, saveloadmanager)
        self.current_time = login_time

        # If not a new game instance, update pet status based on time since last save
        if self.player.get_save_time() != 0:
            self.update_pet_status(self.current_time - self.player.get_save_time())
        self.buttons = button_list
        self.sprites = sprites_list
        self.background = background
        self.status_list = ["hunger", "hydration", "mood", "energy"]
        self.pet_outfit = []
        self.outfit_sprites = pygame.sprite.Group()
        self.timer = 0

        # If game load starts with outfit items, add to sprites for drawing
        if len(self.pet_outfit) != 0:
            for article in self.pet_outfit:
                new_size = (450, 450)
                image = pygame.image.load(article.get_image_path())
                image = pygame.transform.scale(image, new_size)
                article_sprite = PetSprite(image, image, image, 225, 220)
                self.outfit_sprites.add(article_sprite)

        # Initialize Dynamic Status Bars that adjust length based on Pet status
        self.status_bars = [
            Button("", 22, 75, 125*self.pet.get_hunger(), 10,
                   'white', 'white', "cornsilk", False, False, None),
            Button("", 182, 75, 125*self.pet.get_hydration(), 10,
                   'white', 'white',"cornsilk", False, False, None),
            Button("", 342, 75, 125*self.pet.get_clean_level(), 10,
                   'white', 'white',"cornsilk", False, False, None),
            Button("", 502, 75, 125*self.pet.get_energy(), 10,
                   'white', 'white',"cornsilk", False, False, None),
            Button("", 382, 250, 125*self.pet.get_mood(), 10,
                   'white', 'white',"cornsilk", False, False, None)]

        # Add status bars to main button list
        for i in range(len(self.status_bars)):
            self.buttons.append(self.status_bars[i])

    def run(self):
        '''Run main game loop for Home game state'''
        self.display.blit(self.background, (0, 0))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            # Detect button hovers and clicks
            for button in self.buttons:
                button.update(event, self)
            
            # Detect the user's cursor hovering over Pet Sprite
            self.sprites.update()

        # Call pet object to update as sub statuses update
        self.pet.update_mood()

        self.count_timer()
        self.update_credits()
        self.update_outfit()
        self.sprites.draw(self.display)
        self.outfit_sprites.draw(self.display)
        self.adjust_status()
        for button in self.buttons:
            button.draw(self.display)
        
    def open_inventory(self):
        '''Switch game state to inventory with no filter applied'''
        self.gameStateManager.set_state('inventory')
        self.player.set_filter('none')

    def open_shop(self):
        'Switch game state to Shop'
        self.gameStateManager.set_state('shop')

    def quit_game(self):
        pygame.quit()
        sys.exit()

    def open_hunger(self):
        'Switch game state to inventory with food filter'
        self.player.set_filter('food')
        self.gameStateManager.set_state('inventory')

    def open_hydration(self):
        'Switch game state to inventory with drink filter'
        self.player.set_filter('drink')
        self.gameStateManager.set_state('inventory')

    def open_minigames(self):
        '''Switch games tate to Minigame menu'''
        self.gameStateManager.set_state('minigame_menu')

    def update_pet_status(self, time_pass):
        '''Updated pet_statuses based on time_pass
        
        Arguments:
        time_pass : float : measures how much time has passed
        between last save timestamp and the most recent game launch
        '''
        self.pet.update_hunger(time_pass*-1*10**-4)
        self.pet.update_hydration(time_pass*-1*10**-4)
        self.pet.update_energy(time_pass*-1*10**-4)

    def count_timer(self):
        '''
        Increment self.timer and decrement pet status 
        every 125 "clicks"
        '''
        self.timer += 1
        if self.timer % 125 == 1:
            self.pet.update_hunger(-0.005)
            self.pet.update_hydration(-0.005)
            self.pet.update_energy(-0.005)
            self.pet.update_clean_level(-0.005)

    def adjust_status(self):
        '''Checks current pet statuses and updates display bars'''
        self.buttons[16].change_length(125*self.pet.get_hunger())
        self.buttons[17].change_length(125*self.pet.get_hydration())
        self.buttons[18].change_length(125*self.pet.get_clean_level())
        self.buttons[19].change_length(125*self.pet.get_energy())
        self.buttons[20].change_length(125*self.pet.get_mood())

    def update_credits(self):
        '''Checks current User credit amount and updates Credit display'''
        self.buttons[14] = Button(f"Credits: {self.player.get_credits()}", 
                                  490, SCREEN_HEIGHT-95, 150, 75, 
                                    'green3', 'green3', 'white', False, False, None)

    def update_outfit(self):
        '''
        Detects changes to pet.oufit (if anything has
        been equipped that our Home class is not aware of), resets
        the sprite group and redraws all the updated outfit items
        '''
        if self.pet_outfit != self.pet.get_outfit():
            self.outfit_sprites.empty()
            outfit_list = self.pet.get_outfit()
            for article in outfit_list:
                if article is not None:
                    self.pet_outfit.append(article)
                    new_size = (450, 450)
                    image = pygame.image.load(article.get_image_path())
                    image = pygame.transform.scale(image, new_size)
                    article_sprite = PetSprite(image, image, image, 225, 220)
                    self.outfit_sprites.add(article_sprite)
    
    def save_data(self):
        '''
        Writes Player and Pet Object data to save files. Triggered 
        by btn_save and ONLY by that button, no auto-saving in this
        release
        '''
        self.player.save_timestamp()
        self.saveLoadManager.save_game_data([self.player, self.pet], ["player", "pet"])


## Rest of file initializes data that is imported into game_engine.py, and then
## is passed back into the Home class 

# Instantiate buttons
btn_inventory = Button("Inventory", 15, SCREEN_HEIGHT - 225, 200, 50,
                        'goldenrod3', 'goldenrod1',"cornsilk",
                        False, False, Home.open_inventory)

btn_shop = Button("Open Shop", 15, SCREEN_HEIGHT - 150 , 200, 50,
                  "cadetblue", "cadetblue1","cornsilk", False,
                  False, Home.open_shop)

btn_quit = Button("Quit Game", 15, SCREEN_HEIGHT - 75, 200, 50,
                  "brown3", "brown2","cornsilk",
                  False, False, Home.quit_game)

btn_save = Button("SAVE", 230, SCREEN_HEIGHT - 75, 200, 50,
                    "darkseagreen4", "darkseagreen3","cornsilk",
                    False, False, Home.save_data)

btn_minigames = Button("Minigames", 15, SCREEN_HEIGHT - 300, 200, 50,
                     'cadetblue', 'cadetblue1', 'cornsilk',
                     False, False, Home.open_minigames)

btn_hunger = Button("Hunger", 10, 25, 150, 75,
                     'coral2', 'coral1',"cornsilk",
                     False, True, Home.open_hunger)

btn_hydration = Button("Hydration", 170, 25, 150, 75,
                       'cyan3', 'cyan2',"cornsilk",
                       False, True, Home.open_hydration)

btn_clean = Button("Clean", 330, 25, 150, 75,
                    'cyan3', 'cyan2',"cornsilk",
                    False, True, Home.open_minigames)

btn_mood = Button("Mood", 370, 200, 150, 75,
                   'darkolivegreen3', 'darkolivegreen3',"cornsilk",
                   False, True)

btn_energy = Button('Energy', 490, 25, 150, 75,
                    'orchid3', 'orchid2',"cornsilk",
                    False, True, None)

btn_credits = Button("Credits: ", 490, SCREEN_HEIGHT-95, 150, 75, 
                     'green3', 'green3', 'white',
                     False, False, None)

hunger_shadow = Button("", 22, 75, 125, 10,
                       "gray",'gray',"cornsilk",
                       False, False, None)

hydration_shadow = Button("", 182, 75, 125, 10,
                          'gray', 'gray',"cornsilk",
                          False, False, None)

clean_shadow = Button("", 342, 75, 125, 10,
                     'gray', 'gray',"cornsilk")

mood_shadow = Button("", 382, 250, 125, 10, 'gray', 'gray',"cornsilk",
                     False, False, None)

energy_shadow = Button("", 502, 75, 125, 10,
                       'gray', 'gray',"cornsilk", False, None)

# Create Button list and add all initialized buttons
HOME_BUTTONS = [btn_hunger, btn_hydration, btn_mood, btn_energy, btn_clean,
                hunger_shadow, hydration_shadow, mood_shadow, clean_shadow,
                energy_shadow, btn_inventory, btn_shop, btn_quit, 
                btn_save, btn_credits, btn_minigames]

# Uploading dragon PNGs and converting into pygame images
new_size = (400, 400)
dragon_normal = pygame.image.load(
    'assets/dragon_sprites/dragon0.png')
scaled_dragon_normal = pygame.transform.scale(dragon_normal, new_size)
dragon_happy = pygame.image.load(
    'assets/dragon_sprites/dragon_happy.png')
scaled_dragon_happy = pygame.transform.scale(dragon_happy, new_size)

dragon_blink = pygame.image.load(
    'assets/dragon_sprites/Pet_blink_happy.png'
)
scaled_blink = pygame.transform.scale(dragon_blink, new_size)

# Instantiate a PetSprite with Dragon images
dragon = PetSprite(scaled_dragon_normal, scaled_dragon_happy, scaled_blink, 250, 240)

HOME_SPRITES = pygame.sprite.Group()
HOME_SPRITES.add(dragon)

# Load in background image and scale to screen size
background = pygame.image.load(
    'assets/Background (1).png'
)
BACKGROUND = pygame.transform.scale(background, (SCREEN_WIDTH, SCREEN_HEIGHT))

          




    