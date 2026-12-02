from scene import Scene
import pygame
import sys
from pet_sprite import PetSprite
from button import Button
import random
from pet import Pet

SCREEN_WIDTH = 650
SCREEN_HEIGHT = 640


class Home(Scene):
    def __init__(self, display, gameStateManager, pet, 
                 player, background, button_list, sprites_list,
                 saveloadmanager):
        super().__init__(display, gameStateManager, pet, player, saveloadmanager)
        self.buttons = button_list
        self.sprites = sprites_list
        self.background = background
        self.status_list = ["hunger", "hydration", "mood", "energy"]
        self.pet_outfit = []
        self.outfit_sprites = pygame.sprite.Group()
        if len(self.pet_outfit) != 0:
            for article in self.pet_outfit:
                new_size = (450, 450)
                image = pygame.image.load(article.get_image_path())
                image = pygame.transform.scale(image, new_size)
                article_sprite = PetSprite(image, image, image, 225, 220)
                self.outfit_sprites.add(article_sprite)

    def run(self):
        self.display.blit(self.background, (0, 0))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            for button in self.buttons:
                button.update(event, self)

            self.sprites.update()


        self.adjust_status()
        self.update_credits()
        self.update_outfit()
        self.sprites.draw(self.display)
        self.outfit_sprites.draw(self.display)
        for button in self.buttons:
            button.draw(self.display)

        

    def open_inventory(self):
        self.gameStateManager.set_state('inventory')

    def open_shop(self):
        self.gameStateManager.set_state('shop')

    def quit_game(self):
        pygame.quit()
        sys.exit()

    def open_hunger(self):
        self.gameStateManager.set_state('inventory')

    def open_hydration(self):
        self.gameStateManager.set_state('inventory')

    def open_play(self):
        self.gameStateManager.set_state('inventory')

    def adjust_status(self):
        self.buttons[8].change_length(125*self.pet.get_hunger())
        self.buttons[9].change_length(125*self.pet.get_hydration())
        self.buttons[10].change_length(125*self.pet.get_mood())
        self.buttons[11].change_length(125*self.pet.get_energy())

    def update_credits(self):
        self.buttons[-1] = Button(f"Credits: {self.player.get_credits()}", 490, SCREEN_HEIGHT-95, 150, 75, 
                     'green3', 'green3', 'white', False, False, None)

    def update_outfit(self):
        if self.pet_outfit != self.pet.get_outfit():
            self.outfit_sprites.empty()
            for article in self.pet.get_outfit():
                self.pet_outfit.append(article)
                new_size = (450, 450)
                image = pygame.image.load(article.get_image_path())
                image = pygame.transform.scale(image, new_size)
                article_sprite = PetSprite(image, image, image, 225, 220)
                self.outfit_sprites.add(article_sprite)


    def save_data(self):
        self.saveLoadManager.save_game_data([self.player, self.pet], ["player", "pet"])


# Instantiate buttons
btn_inventory = Button("Inventory", 15, SCREEN_HEIGHT - 225, 200, 50,
                        'goldenrod3', 'goldenrod1',"cornsilk", False, False, Home.open_inventory)
btn_shop = Button("Open Shop", 15, SCREEN_HEIGHT - 150 , 200, 50,
                  "cadetblue", "cadetblue1","cornsilk", False, False, Home.open_shop)
btn_quit = Button("Quit Game", 15, SCREEN_HEIGHT - 75, 200, 50,
                  "brown3", "brown2","cornsilk", False, False, Home.quit_game)
btn_save = Button("SAVE", 230, SCREEN_HEIGHT - 75, 200, 50,
                    "darkseagreen4", "darkseagreen3","cornsilk", False, False, Home.save_data)
btn_hunger = Button("Hunger", 10, 25, 150, 75,
                     'coral2', 'coral1',"cornsilk", False, True, Home.open_hunger)
btn_hydration = Button("Hydration", 170, 25, 150, 75,
                       'cyan3', 'cyan2',"cornsilk", False, True, Home.open_hydration)
btn_mood = Button("Mood", 330, 25, 150, 75,
                   'darkolivegreen3', 'darkolivegreen3',"cornsilk", False, True)
btn_energy = Button('Energy', 490, 25, 150, 75,
                    'orchid3', 'orchid2',"cornsilk", False, True, Home.open_play)

btn_credits = Button("Credits: ", 490, SCREEN_HEIGHT-95, 150, 75, 
                     'green3', 'green3', 'white', False, False, None)

# Create buttons that represent the actual PetCare statues
hunger_shadow = Button("", 22, 75, 125, 10,
                       "gray",'gray',"cornsilk",  False, None)
hunger_bar = Button("", 22, 75, 0, 10,
                    'white', 'white', "cornsilk")


hydration_shadow = Button("", 182, 75, 125, 10,
                          'gray', 'gray',"cornsilk", False, None)
hydration_bar = Button("", 182, 75, 0, 10,
                       'white', 'white',"cornsilk")


mood_shadow = Button("", 342, 75, 125, 10,
                     'gray', 'gray',"cornsilk")
mood_bar = Button("", 342, 75, 0, 10,
                  'white', 'white',"cornsilk")


energy_shadow = Button("", 502, 75, 125, 10,
                       'gray', 'gray',"cornsilk", False, None)
energy_bar = Button("", 502, 75, 0, 10,
                    'white', 'white',"cornsilk", False, None)

# Create Button list and add all created buttons
HOME_BUTTONS = [btn_hunger, btn_hydration, btn_mood, btn_energy,
                hunger_shadow, hydration_shadow, mood_shadow,
                energy_shadow, hunger_bar, hydration_bar, mood_bar,
                energy_bar, btn_inventory, btn_shop, btn_quit, 
                btn_save, btn_credits]


# Uploading dragon PNGs and converting into pygame images
new_size = (400, 400)
dragon_normal = pygame.image.load(
    '/Users/kevincellucci/Downloads/School_Work/CIS 350 - Software '
    'Engineering/Pet Sim Project/pet_simulator/practice_code/assets/dragon0.png')
scaled_dragon_normal = pygame.transform.scale(dragon_normal, new_size)
dragon_happy = pygame.image.load(
    '/Users/kevincellucci/Downloads/School_Work/CIS 350 - Software '
    'Engineering/Pet Sim Project/pet_simulator/practice_code/assets/dragon_happy.png')
scaled_dragon_happy = pygame.transform.scale(dragon_happy, new_size)

dragon_blink = pygame.image.load(
    '/Users/kevincellucci/Downloads/School_Work/CIS 350 - Software Engineering/Pet Sim Project/pet_simulator/practice_code/assets/Pet_blink_happy.png'
)
scaled_blink = pygame.transform.scale(dragon_blink, new_size)



# Instantiating a PetSprite with Dragon images
dragon = PetSprite(scaled_dragon_normal, scaled_dragon_happy, scaled_blink, 250, 240)

HOME_SPRITES = pygame.sprite.Group()
HOME_SPRITES.add(dragon)

background = pygame.image.load(
    '/Users/kevincellucci/Downloads/School_Work/CIS 350 - Software Engineering/Pet Sim Project/pet_simulator/practice_code/assets/Background (1).png'
)
BACKGROUND = pygame.transform.scale(background, (SCREEN_WIDTH, SCREEN_HEIGHT))

          




    