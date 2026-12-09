from scenes.scene import Scene
import pygame
import sys
from parent_classes.pet_sprite import PetSprite
from parent_classes.button import Button


SCREEN_WIDTH = 650
SCREEN_HEIGHT = 640


class Home(Scene):
    def __init__(self, display, gameStateManager, pet, 
                 player, background, login_time, button_list, sprites_list,
                 saveloadmanager):
        super().__init__(display, gameStateManager, pet, player, saveloadmanager)
        self.current_time = login_time
        if self.player.get_save_time() != 0:
            self.update_pet_status(self.current_time - self.player.get_save_time())
        self.buttons = button_list
        self.sprites = sprites_list
        self.background = background
        self.status_list = ["hunger", "hydration", "mood", "energy"]
        self.pet_outfit = []
        self.outfit_sprites = pygame.sprite.Group()
        self.timer = 0
        if len(self.pet_outfit) != 0:
            for article in self.pet_outfit:
                new_size = (450, 450)
                image = pygame.image.load(article.get_image_path())
                image = pygame.transform.scale(image, new_size)
                article_sprite = PetSprite(image, image, image, 225, 220)
                self.outfit_sprites.add(article_sprite)


        self.status_bars = [
            Button("", 22, 75, 125*self.pet.get_hunger(), 10,'white', 'white', "cornsilk", False, False, None),
            Button("", 182, 75, 125*self.pet.get_hydration(), 10,'white', 'white',"cornsilk", False, False, None),
            Button("", 342, 75, 125*self.pet.get_clean_level(), 10,'white', 'white',"cornsilk", False, False, None),
            Button("", 502, 75, 125*self.pet.get_energy(), 10,'white', 'white',"cornsilk", False, False, None),
            Button("", 382, 250, 125*self.pet.get_mood(), 10, 'white', 'white',"cornsilk", False, False, None)]
        for i in range(len(self.status_bars)):
            self.buttons.append(self.status_bars[i])


    


    def run(self):
        self.display.blit(self.background, (0, 0))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            for button in self.buttons:
                button.update(event, self)

            self.sprites.update()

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
        self.gameStateManager.set_state('inventory')
        self.player.set_filter('none')

    def open_shop(self):
        self.gameStateManager.set_state('shop')

    def quit_game(self):
        pygame.quit()
        sys.exit()

    def open_hunger(self):
        self.player.set_filter('food')
        self.gameStateManager.set_state('inventory')

    def open_hydration(self):
        self.player.set_filter('drink')
        self.gameStateManager.set_state('inventory')

    def open_play(self):
        self.gameStateManager.set_state('inventory')

    def open_minigames(self):
        self.gameStateManager.set_state('minigame_menu')

    def update_pet_status(self, time_pass):
        self.pet.update_hunger(time_pass*-1*10**-4)
        self.pet.update_hydration(time_pass*-1*10**-4)
        self.pet.update_energy(time_pass*-1*10**-4)

    def count_timer(self):
        self.timer += 1
        if self.timer % 125 == 1:
            self.pet.update_hunger(-0.005)
            self.pet.update_hydration(-0.005)
            self.pet.update_energy(-0.005)
            self.pet.update_clean_level(-0.005)

        

    def adjust_status(self):
        self.buttons[16].change_length(125*self.pet.get_hunger())
        self.buttons[17].change_length(125*self.pet.get_hydration())
        self.buttons[18].change_length(125*self.pet.get_clean_level())
        self.buttons[19].change_length(125*self.pet.get_energy())
        self.buttons[20].change_length(125*self.pet.get_mood())

    def update_credits(self):
        self.buttons[14] = Button(f"Credits: {self.player.get_credits()}", 490, SCREEN_HEIGHT-95, 150, 75, 
                     'green3', 'green3', 'white', False, False, None)

    def update_outfit(self):
        if self.pet_outfit != self.pet.get_outfit():
            self.outfit_sprites.empty()
            outfit_list = self.pet.get_outfit()
            #sorted_oufit = sorted(outfit_list, key=lambda x: 'Shirt' not in x.get_name())
            for article in outfit_list:
                if article is not None:
                    self.pet_outfit.append(article)
                    new_size = (450, 450)
                    image = pygame.image.load(article.get_image_path())
                    image = pygame.transform.scale(image, new_size)
                    article_sprite = PetSprite(image, image, image, 225, 220)
                    self.outfit_sprites.add(article_sprite)
    


    def save_data(self):
        self.player.save_timestamp()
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
btn_minigames = Button("Minigames", 15, SCREEN_HEIGHT - 300, 200, 50,
                     'cadetblue', 'cadetblue1', 'cornsilk', False, False, Home.open_minigames)
btn_hunger = Button("Hunger", 10, 25, 150, 75,
                     'coral2', 'coral1',"cornsilk", False, True, Home.open_hunger)
btn_hydration = Button("Hydration", 170, 25, 150, 75,
                       'cyan3', 'cyan2',"cornsilk", False, True, Home.open_hydration)
btn_clean = Button("Clean", 330, 25, 150, 75,
                    'cyan3', 'cyan2',"cornsilk", False, True, Home.open_minigames)
btn_mood = Button("Mood", 370, 200, 150, 75,
                   'darkolivegreen3', 'darkolivegreen3',"cornsilk", False, True)
btn_energy = Button('Energy', 490, 25, 150, 75,
                    'orchid3', 'orchid2',"cornsilk", False, True, Home.open_play)

btn_credits = Button("Credits: ", 490, SCREEN_HEIGHT-95, 150, 75, 
                     'green3', 'green3', 'white', False, False, None)

# Create buttons that represent the actual PetCare statues
hunger_shadow = Button("", 22, 75, 125, 10,
                       "gray",'gray',"cornsilk",  False, False, None)
#hunger_bar = Button("", 22, 75, 0, 10,
#                    'white', 'white', "cornsilk")


hydration_shadow = Button("", 182, 75, 125, 10,
                          'gray', 'gray',"cornsilk", False, False, None)
#hydration_bar = Button("", 182, 75, 0, 10,
#                       'white', 'white',"cornsilk")

clean_shadow = Button("", 342, 75, 125, 10,
                     'gray', 'gray',"cornsilk")

mood_shadow = Button("", 382, 250, 125, 10, 'gray', 'gray',"cornsilk", False, False, None)
#mood_bar = Button("", 342, 75, 0, 10,'white', 'white',"cornsilk")


energy_shadow = Button("", 502, 75, 125, 10,
                       'gray', 'gray',"cornsilk", False, None)
#energy_bar = Button("", 502, 75, 0, 10,'white', 'white',"cornsilk", False, None)


# Create Button list and add all created buttons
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



# Instantiating a PetSprite with Dragon images
dragon = PetSprite(scaled_dragon_normal, scaled_dragon_happy, scaled_blink, 250, 240)

HOME_SPRITES = pygame.sprite.Group()
HOME_SPRITES.add(dragon)

background = pygame.image.load(
    'assets/Background (1).png'
)
BACKGROUND = pygame.transform.scale(background, (SCREEN_WIDTH, SCREEN_HEIGHT))

          




    