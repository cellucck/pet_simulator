
import pygame
import random
import os
import math

pygame.init()
WHITE = (255, 255, 255)
DARK = (85, 70, 95)
PINK = (255, 180, 195)
BLUE = (115, 190, 225)
RED = (225, 90, 110)
GREEN = (75, 155, 85)
PURPLE = (190, 155, 220)
GRASS = (105, 190, 105)
DARK_GRASS = (65, 145, 75)
SKY = (190, 230, 255)
SUN = (255, 220, 105)

WIDTH, HEIGHT = 650, 640

title_font = pygame.font.SysFont("timesnewroman", 55, bold=True)
font = pygame.font.SysFont("timesnewroman", 30)
small_font = pygame.font.SysFont("timesnewroman", 23)
countdown_font = pygame.font.SysFont("timesnewroman", 110, bold=True)

class ToyCatcher:
    def __init__(self, gamestatemanager):
        self.gameStateManager = gamestatemanager
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Toy Catcher")
        self.clock = pygame.time.Clock()
        self.playing = True

        # Existing pet sprites from the project
        self.normal_pet = self.load_image(
            '/Users/kevincellucci/Downloads/School_Work/CIS 350 - Software Engineering/Pet Sim Project/pet_simulator/practice_code/assets/dragon0.png',
            (190, 190)
        )

        self.happy_pet = self.load_image(
            '/Users/kevincellucci/Downloads/School_Work/CIS 350 - Software Engineering/Pet Sim Project/pet_simulator/practice_code/assets/dragon_happy.png',
            (190, 190)
        )

        # Rope toy from Downloads
        self.toy_image = self.load_image(
            '/Users/kevincellucci/Downloads/School_Work/CIS 350 - Software Engineering/Pet Sim Project/pet_simulator/practice_code/assets/Toys/Toy_rope.png',
            (190, 125)
        )

        self.pet_rect = self.normal_pet.get_rect(center=(WIDTH // 2, 535))
        self.toy_rect = self.toy_image.get_rect()

        self.STATE_START = "start"
        self.STATE_COUNTDOWN = "countdown"
        self.STATE_PLAYING = "playing"
        self.STATE_GAME_OVER = "game_over"

        self.state = self.STATE_START

        self.dragging = False
        self.drag_offset = (0, 0)

        self.catches = 0
        self.misses = 0
        self.previous_time = None

        self.run_start = 0
        self.countdown_start = 0

    def load_image(self, path, size):
        image = pygame.image.load(path).convert_alpha()
        return pygame.transform.smoothscale(image, size)

    def spawn_toy(self):
        self.toy_rect.x = random.randint(
            35, WIDTH - self.toy_rect.width - 35
        )
        self.toy_rect.y = - self.toy_rect.height - random.randint(0, 120)


    def draw_background(self):
        # Sky
        self.screen.fill(SKY)

        # Sun
        sun_x, sun_y = 850, 115

        for angle in range(0, 360, 45):
            start_x = sun_x + math.cos(math.radians(angle)) * 55
            start_y = sun_y + math.sin(math.radians(angle)) * 55
            end_x = sun_x + math.cos(math.radians(angle)) * 75
            end_y = sun_y + math.sin(math.radians(angle)) * 75

            pygame.draw.line(
                self.screen, SUN,
                (int(start_x), int(start_y)),
                (int(end_x), int(end_y)),
                5
            )

        pygame.draw.circle(self.screen, SUN, (sun_x, sun_y), 42)

        # Soft clouds
        pygame.draw.circle(self.screen, WHITE, (150, 105), 25)
        pygame.draw.circle(self.screen, WHITE, (180, 90), 32)
        pygame.draw.circle(self.screen, WHITE, (215, 105), 25)

        pygame.draw.circle(self.screen, WHITE, (490, 150), 22)
        pygame.draw.circle(self.screen, WHITE, (520, 135), 30)
        pygame.draw.circle(self.screen, WHITE, (555, 150), 22)

        # Grass
        pygame.draw.rect(
            self.screen, GRASS,
            (0, 590, WIDTH, 110)
        )

        # Grass blades
        for x in range(0, WIDTH, 22):
            height = random.Random(x).randint(8, 20)

            pygame.draw.line(
                self.screen, DARK_GRASS,
                (x, 590),
                (x - 5, 590 - height),
                3
            )

            pygame.draw.line(
                self.screen, DARK_GRASS,
                (x + 5, 590),
                (x + 10, 590 - height),
                3
            )


    def draw_center_text(self, text, y, selected_font, color=DARK):
        rendered = selected_font.render(text, True, color)

        self.screen.blit(
            rendered,
            (WIDTH // 2 - rendered.get_width() // 2, y)
        )


    def draw_hud(self, elapsed):
        timer = font.render(
            f"Time: {elapsed:.1f}s", True, DARK
        )
        self.screen.blit(timer, (30, 22))

        score = font.render(
            f"Toys caught: {self.catches}", True, DARK
        )
        self.screen.blit(score, (350, 22))

        for i in range(3):
            color = RED if i < self.misses else (190, 205, 220)

            x_mark = title_font.render("X", True, color)
            self.screen.blit(x_mark, (350 + i * 48, 50))


    def start_countdown(self):
        global state, countdown_start
        global catches, misses, dragging

        self.state = self.STATE_COUNTDOWN
        countdown_start = pygame.time.get_ticks()

        catches = 0
        misses = 0
        self.dragging = False

        self.pet_rect.center = (WIDTH // 2, 510)
        self.spawn_toy()


    def finish_game(self, elapsed):
        global state, previous_time, dragging

        self.state = self.STATE_GAME_OVER
        previous_time = elapsed
        self.dragging = False



    def run(self):
        while self.playing:
            self.clock.tick(60)
            current_time = pygame.time.get_ticks()

            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    pygame.quit()

                if event.type == pygame.KEYDOWN:

                    if self.state == self.STATE_START:
                        if event.key == pygame.K_RETURN:
                            self.start_countdown()

                    elif self.state == self.STATE_GAME_OVER:
                        if event.key == pygame.K_RETURN:
                            self.gameStateManager.go_back()
                            self.playing = False

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1 and self.state == self.STATE_PLAYING:

                        if self.pet_rect.collidepoint(event.pos):
                            self.dragging = True

                            drag_offset = (
                                self.pet_rect.x - event.pos[0],
                                self.pet_rect.y - event.pos[1]
                            )

                if event.type == pygame.MOUSEBUTTONUP:
                    if event.button == 1:
                        self.dragging = False

                if event.type == pygame.MOUSEMOTION:
                    if self.dragging and self.state == self.STATE_PLAYING:

                        self.pet_rect.x = event.pos[0] + drag_offset[0]
                        self.pet_rect.y = event.pos[1] + drag_offset[1]

                        self.pet_rect.clamp_ip(
                            pygame.Rect(0, 100, WIDTH, 490)
                        )

            # Countdown
            if self.state == self.STATE_COUNTDOWN:

                countdown_elapsed = (
                    current_time - countdown_start
                ) / 1000

                if countdown_elapsed >= 4:
                    self.state = self.STATE_PLAYING
                    run_start = current_time

            # Main game
            if self.state == self.STATE_PLAYING:

                elapsed = (current_time - run_start) / 1000

                # Faster toys, with speed increasing over time
                fall_speed = 5.0 + elapsed * 0.30 + self.catches * 0.12
                self.toy_rect.y += fall_speed

                # Much smaller catching area
                catch_zone = self.pet_rect.inflate(-155, -155)

                if catch_zone.colliderect(self.toy_rect):
                    self.catches += 1
                    self.spawn_toy()

                elif self.toy_rect.top > HEIGHT:
                    self.misses += 1

                    if self.misses >= 3:
                        self.finish_game(elapsed)
                    else:
                        self.spawn_toy()

            # Draw scene
            self.draw_background()

            if self.state == self.STATE_START:

                self.screen.blit(self.normal_pet, self.pet_rect)

                self.draw_center_text(
                    "Toy Catcher", 85, title_font, PURPLE
                )

                self.draw_center_text(
                    "CATCH THE TOY!",
                    180, font, DARK
                )

                self.draw_center_text(
                    "Drag your pet to catch the falling rope toy.",
                    230, small_font
                )

                self.draw_center_text(
                    "Don't let 3 toys get away!",
                    270, small_font
                )

                self.draw_center_text(
                    "Press ENTER to start",
                    345, font, GREEN
                )

                if self.previous_time is not None:
                    self.draw_center_text(
                        f"Previous time: {previous_time:.1f} seconds",
                        410, small_font
                    )

            elif self.state == self.STATE_COUNTDOWN:

                self.screen.blit(self.normal_pet, self.pet_rect)
                self.screen.blit(self.toy_image, self.toy_rect)

                countdown_elapsed = (
                    current_time - countdown_start
                ) / 1000

                if countdown_elapsed < 3:
                    number = str(3 - int(countdown_elapsed))

                    self.draw_center_text(
                        number, 180, countdown_font, PURPLE
                    )
                else:
                    self.draw_center_text(
                        "GO!", 180, countdown_font, GREEN
                    )

            elif self.state == self.STATE_PLAYING:

                elapsed = (current_time - run_start) / 1000

                self.screen.blit(self.toy_image, self.toy_rect)
                self.screen.blit(self.normal_pet, self.pet_rect)

                self.draw_hud(elapsed)

            elif self.state == self.STATE_GAME_OVER:

                self.screen.blit(self.happy_pet, self.pet_rect)

                self.draw_center_text(
                    "Game Over!", 90, title_font, PURPLE
                )

                self.draw_center_text(
                    f"Toys caught: {self.catches}",
                    165, font
                )

                self.draw_center_text(
                    f"Survival time: {previous_time:.1f} seconds",
                    215, font
                )

                self.draw_center_text(
                    "Your pet had so much fun!",
                    280, small_font, GREEN
                )

                self.draw_center_text(
                    "Press ENTER to return to Home Screen",
                    345, small_font
                )

                self.draw_hud(previous_time)

            pygame.display.flip()
        return self.catches

