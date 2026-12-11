
import pygame
import random
from scenes.scene import Scene

pygame.init()
WHITE = (255, 255, 255)
PINK = (255, 180, 195)
BLUE = (100, 185, 230)
DARK = (90, 75, 100)
PALE_BLUE = (205, 235, 250)
PURPLE = (220, 185, 245)
GREEN = (80, 165, 115)

WIDTH, HEIGHT = 650, 640

title_font = pygame.font.SysFont("timesnewroman", 42, bold=True)
font = pygame.font.SysFont("timesnewroman", 25)
button_font = pygame.font.SysFont("timesnewroman", 27, bold=True)


class BathGame(Scene):
    def __init__(self, gamestatemanager):
        self.gameStateManager = gamestatemanager
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.clock = pygame.time.Clock()
        self.happy_path = 'assets/dragon_sprites/dragon_happy.png'
        self.sad_path = 'assets/dragon_sprites/dragon_sad.png'


        self.happy_pet = self.load_pet(self.happy_path)
        self.sad_pet = self.load_pet(self.sad_path)


        self.pet_rect = pygame.Rect(125, 180, 390, 390)

        self.SOAP = "soap"
        self.WATER = "water"

        self.tool = self.SOAP
        self.soap_amount = 0
        self.rinse_amount = 0
        self.MAX_AMOUNT = 100

        self.bubbles = []
        self.mouse_held = False
        self.finished = False
        self.running = True

        self.soap_button = pygame.Rect(25, 550, 220, 55)
        self.water_button = pygame.Rect(400, 550, 220, 55)

    def load_pet(self, path):
        image = pygame.image.load(path).convert_alpha()
        return pygame.transform.smoothscale(image, (390, 390))


    def draw_background(self):
        self.screen.fill((235, 246, 255))

        for x in range(0, WIDTH, 80):
            pygame.draw.line(
                self.screen, (220, 235, 245),
                (x, 0), (x, HEIGHT), 2
            )

        for y in range(0, HEIGHT, 80):
            pygame.draw.line(
                self.screen, (220, 235, 245),
                (0, y), (WIDTH, y), 2
            )

        pygame.draw.rect(
            self.screen, (220, 235, 245),
            (0, 590, WIDTH, 110)
        )


    def draw_bathtub(self):
        pygame.draw.ellipse(
            self.screen, WHITE,
            (50, 445, 580, 175)
        )

        pygame.draw.rect(
            self.screen, (235, 245, 255),
            (60, 485, 560, 105),
            border_radius=35
        )

        pygame.draw.rect(
            self.screen, (150, 205, 235),
            (60, 485, 560, 105),
            5, border_radius=35
        )

        pygame.draw.ellipse(
            self.screen, PALE_BLUE,
            (70, 465, 540, 95)
        )

        pygame.draw.ellipse(
            self.screen, WHITE,
            (50, 450, 580, 65)
        )

        pygame.draw.ellipse(
            self.screen, (150, 205, 235),
            (50, 450, 580, 65), 5
        )


    def draw_bubbles(self):
        for bubble in self.bubbles:
            x, y, radius = bubble

            pygame.draw.circle(
                self.screen, (245, 225, 255),
                (int(x), int(y)), radius
            )

            pygame.draw.circle(
                self.screen, WHITE,
                (int(x - radius / 3), int(y - radius / 3)),
                max(2, radius // 4)
            )

            pygame.draw.circle(
                self.screen, PURPLE,
                (int(x), int(y)), radius, 2
            )


    def draw_button(self, rect, color, text, selected):
        pygame.draw.rect(
            self.screen, color, rect,
            border_radius=15
        )

        border_color = DARK if selected else WHITE

        pygame.draw.rect(
            self.screen, border_color, rect,
            3, border_radius=15
        )

        label = button_font.render(text, True, DARK)

        self.screen.blit(
            label,
            (
                rect.centerx - label.get_width() // 2,
                rect.centery - label.get_height() // 2
            )
        )


    def draw_progress_bar(self, x, y, amount, color):
        pygame.draw.rect(
            self.screen, WHITE,
            (x, y, 250, 22),
            border_radius=11
        )

        if amount > 0:
            pygame.draw.rect(
                self.screen, color,
                (x, y, int(250 * amount / self.MAX_AMOUNT), 22),
                border_radius=11
            )

        pygame.draw.rect(
            self.screen, DARK,
            (x, y, 250, 22),
            2, border_radius=11
        )


    def draw_soap_tool(self, mx, my):
        pygame.draw.rect(
            self.screen, PINK,
            (mx - 28, my - 18, 56, 36),
            border_radius=10
        )

        pygame.draw.rect(
            self.screen, WHITE,
            (mx - 28, my - 18, 56, 36),
            3, border_radius=10
        )


    def draw_water_tool(self, mx, my):
        pygame.draw.line(
            self.screen, DARK,
            (mx, my + 25),
            (mx + 15, my - 5), 9
        )

        pygame.draw.ellipse(
            self.screen, (180, 195, 210),
            (mx - 35, my - 25, 65, 30)
        )

        pygame.draw.ellipse(
            self.screen, BLUE,
            (mx - 35, my - 25, 65, 30), 3
        )

        for i in range(5):
            dx = -20 + i * 10

            pygame.draw.circle(
                self.screen, BLUE,
                (mx + dx, my + 25 + (i % 2) * 8), 3
            )


    def reset_game(self):
        #global soap_amount, rinse_amount, bubbles
        #global finished, tool, mouse_held

        self.soap_amount = 0
        self.rinse_amount = 0
        self.bubbles = []
        self.finished = False
        self.tool = self.SOAP
        self.mouse_held = False

    def run(self):
        self.running = True
        self.reset_game()
        while self.running:
            self.clock.tick(60)
            mx, my = pygame.mouse.get_pos()

            for event in pygame.event.get():
                                

                if event.type == pygame.QUIT:
                    self.running = False
                    pygame.quit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        self.running = False
                        self.gameStateManager.go_back()
        

                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

                    if self.soap_button.collidepoint(event.pos):
                        self.tool = self.SOAP
                        self.mouse_held = False

                    elif self.water_button.collidepoint(event.pos):
                        if self.soap_amount >= self.MAX_AMOUNT:
                            self.tool = self.WATER
                        self.mouse_held = False

                    else:
                        self.mouse_held = True

                if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                    self.mouse_held = False

            if self.mouse_held and not self.finished and self.pet_rect.collidepoint(mx, my):

                if self.tool == self.SOAP and self.soap_amount < self.MAX_AMOUNT:
                    self.soap_amount = min(
                        self.MAX_AMOUNT,
                        self.soap_amount + 0.3
                    )

                    if random.random() < 0.3:
                        self.bubbles.append([
                            mx + random.randint(-35, 35),
                            my + random.randint(-35, 35),
                            random.randint(9, 18)
                        ])

                elif self.tool == self.WATER and self.soap_amount >= self.MAX_AMOUNT:
                    self.rinse_amount = min(
                        self.MAX_AMOUNT,
                        self.rinse_amount + 0.4
                    )

                    if self.bubbles and random.random() < 0.5:
                        self.bubbles.pop(random.randrange(len(self.bubbles)))

            if self.soap_amount >= self.MAX_AMOUNT and self.rinse_amount >= self.MAX_AMOUNT:
                self.finished = True

            self.draw_background()
            self.draw_bathtub()

            if self.finished:
                self.screen.blit(self.happy_pet, self.pet_rect)
            else:
                self.screen.blit(self.sad_pet, self.pet_rect)

            self.draw_bubbles()

            if self.finished:
                instruction = "Your pet is all clean!"
            elif self.tool == self.SOAP:
                instruction = "Drag your mouse to wash your pet!"
            elif self.soap_amount < self.MAX_AMOUNT:
                instruction = "Soap your pet first!"
            else:
                instruction = "Drag your mouse to rinse your pet!"

            instruction_text = font.render(
                instruction, True, DARK
            )

            self.screen.blit(
                instruction_text,
                (
                    WIDTH // 2 - instruction_text.get_width() // 2,
                    85
                )
            )

            self.draw_progress_bar(30, 160, self.soap_amount, PINK)
            self.draw_progress_bar(380, 160, self.rinse_amount, BLUE)

            self.draw_button(
                self.soap_button, PINK, "SOAP", self.tool == self.SOAP
            )

            self.draw_button(
                self.water_button, BLUE, "WATER", self.tool == self.WATER
            )

            if self.mouse_held:
                if self.tool == self.SOAP:
                    self.draw_soap_tool(mx, my)
                else:
                    self.draw_water_tool(mx, my)

            if self.finished:
                message = title_font.render(
                    "All clean!", True, GREEN
                )

                self.screen.blit(
                    message,
                    (
                        WIDTH // 2 - message.get_width() // 2,
                        115
                    )
                )

                restart = font.render(
                    "Press R to Return Home!",
                    True, DARK
                )

                self.screen.blit(
                    restart,
                    (
                        WIDTH // 2 - restart.get_width() // 2,
                        HEIGHT // 2 - 150
                    )
                )

            pygame.display.flip()

