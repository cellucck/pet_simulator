
import pygame
import random
import os
import math

pygame.init()

WIDTH, HEIGHT = 1000, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Toy Catcher")
clock = pygame.time.Clock()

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

title_font = pygame.font.SysFont("timesnewroman", 55, bold=True)
font = pygame.font.SysFont("timesnewroman", 30)
small_font = pygame.font.SysFont("timesnewroman", 23)
countdown_font = pygame.font.SysFont("timesnewroman", 110, bold=True)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "..", "practice_code", "assets")


def load_image(path, size):
    image = pygame.image.load(path).convert_alpha()
    return pygame.transform.smoothscale(image, size)


# Existing pet sprites from the project
normal_pet = load_image(
    os.path.join(ASSETS_DIR, "dragon0.png"),
    (190, 190)
)

happy_pet = load_image(
    os.path.join(ASSETS_DIR, "dragon_happy.png"),
    (190, 190)
)

# Rope toy from Downloads
toy_image = load_image(
    r"C:\Users\sophi\Downloads\Toy_rope.png",
    (190, 125)
)

pet_rect = normal_pet.get_rect(center=(WIDTH // 2, 535))
toy_rect = toy_image.get_rect()

STATE_START = "start"
STATE_COUNTDOWN = "countdown"
STATE_PLAYING = "playing"
STATE_GAME_OVER = "game_over"

state = STATE_START

dragging = False
drag_offset = (0, 0)

catches = 0
misses = 0
previous_time = None

run_start = 0
countdown_start = 0


def spawn_toy():
    toy_rect.x = random.randint(
        35, WIDTH - toy_rect.width - 35
    )
    toy_rect.y = -toy_rect.height - random.randint(0, 120)


def draw_background():
    # Sky
    screen.fill(SKY)

    # Sun
    sun_x, sun_y = 850, 115

    for angle in range(0, 360, 45):
        start_x = sun_x + math.cos(math.radians(angle)) * 55
        start_y = sun_y + math.sin(math.radians(angle)) * 55
        end_x = sun_x + math.cos(math.radians(angle)) * 75
        end_y = sun_y + math.sin(math.radians(angle)) * 75

        pygame.draw.line(
            screen, SUN,
            (int(start_x), int(start_y)),
            (int(end_x), int(end_y)),
            5
        )

    pygame.draw.circle(screen, SUN, (sun_x, sun_y), 42)

    # Soft clouds
    pygame.draw.circle(screen, WHITE, (150, 105), 25)
    pygame.draw.circle(screen, WHITE, (180, 90), 32)
    pygame.draw.circle(screen, WHITE, (215, 105), 25)

    pygame.draw.circle(screen, WHITE, (490, 150), 22)
    pygame.draw.circle(screen, WHITE, (520, 135), 30)
    pygame.draw.circle(screen, WHITE, (555, 150), 22)

    # Grass
    pygame.draw.rect(
        screen, GRASS,
        (0, 590, WIDTH, 110)
    )

    # Grass blades
    for x in range(0, WIDTH, 22):
        height = random.Random(x).randint(8, 20)

        pygame.draw.line(
            screen, DARK_GRASS,
            (x, 590),
            (x - 5, 590 - height),
            3
        )

        pygame.draw.line(
            screen, DARK_GRASS,
            (x + 5, 590),
            (x + 10, 590 - height),
            3
        )


def draw_center_text(text, y, selected_font, color=DARK):
    rendered = selected_font.render(text, True, color)

    screen.blit(
        rendered,
        (WIDTH // 2 - rendered.get_width() // 2, y)
    )


def draw_hud(elapsed):
    timer = font.render(
        f"Time: {elapsed:.1f}s", True, DARK
    )
    screen.blit(timer, (30, 22))

    score = font.render(
        f"Toys caught: {catches}", True, DARK
    )
    screen.blit(score, (350, 22))

    for i in range(3):
        color = RED if i < misses else (190, 205, 220)

        x_mark = title_font.render("X", True, color)
        screen.blit(x_mark, (820 + i * 48, 8))


def start_countdown():
    global state, countdown_start
    global catches, misses, dragging

    state = STATE_COUNTDOWN
    countdown_start = pygame.time.get_ticks()

    catches = 0
    misses = 0
    dragging = False

    pet_rect.center = (WIDTH // 2, 510)
    spawn_toy()


def finish_game(elapsed):
    global state, previous_time, dragging

    state = STATE_GAME_OVER
    previous_time = elapsed
    dragging = False


running = True

while running:
    clock.tick(60)
    current_time = pygame.time.get_ticks()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if state == STATE_START:
                if event.key == pygame.K_RETURN:
                    start_countdown()

            elif state == STATE_GAME_OVER:
                if event.key == pygame.K_RETURN:
                    start_countdown()

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and state == STATE_PLAYING:

                if pet_rect.collidepoint(event.pos):
                    dragging = True

                    drag_offset = (
                        pet_rect.x - event.pos[0],
                        pet_rect.y - event.pos[1]
                    )

        if event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1:
                dragging = False

        if event.type == pygame.MOUSEMOTION:
            if dragging and state == STATE_PLAYING:

                pet_rect.x = event.pos[0] + drag_offset[0]
                pet_rect.y = event.pos[1] + drag_offset[1]

                pet_rect.clamp_ip(
                    pygame.Rect(0, 100, WIDTH, 490)
                )

    # Countdown
    if state == STATE_COUNTDOWN:

        countdown_elapsed = (
            current_time - countdown_start
        ) / 1000

        if countdown_elapsed >= 4:
            state = STATE_PLAYING
            run_start = current_time

    # Main game
    if state == STATE_PLAYING:

        elapsed = (current_time - run_start) / 1000

        # Faster toys, with speed increasing over time
        fall_speed = 5.0 + elapsed * 0.30 + catches * 0.12
        toy_rect.y += fall_speed

        # Much smaller catching area
        catch_zone = pet_rect.inflate(-155, -155)

        if catch_zone.colliderect(toy_rect):
            catches += 1
            spawn_toy()

        elif toy_rect.top > HEIGHT:
            misses += 1

            if misses >= 3:
                finish_game(elapsed)
            else:
                spawn_toy()

    # Draw scene
    draw_background()

    if state == STATE_START:

        screen.blit(normal_pet, pet_rect)

        draw_center_text(
            "Toy Catcher", 85, title_font, PURPLE
        )

        draw_center_text(
            "CATCH THE TOY!",
            180, font, DARK
        )

        draw_center_text(
            "Drag your pet to catch the falling rope toy.",
            230, small_font
        )

        draw_center_text(
            "Don't let 3 toys get away!",
            270, small_font
        )

        draw_center_text(
            "Press ENTER to start",
            345, font, GREEN
        )

        if previous_time is not None:
            draw_center_text(
                f"Previous time: {previous_time:.1f} seconds",
                410, small_font
            )

    elif state == STATE_COUNTDOWN:

        screen.blit(normal_pet, pet_rect)
        screen.blit(toy_image, toy_rect)

        countdown_elapsed = (
            current_time - countdown_start
        ) / 1000

        if countdown_elapsed < 3:
            number = str(3 - int(countdown_elapsed))

            draw_center_text(
                number, 180, countdown_font, PURPLE
            )
        else:
            draw_center_text(
                "GO!", 180, countdown_font, GREEN
            )

    elif state == STATE_PLAYING:

        elapsed = (current_time - run_start) / 1000

        screen.blit(toy_image, toy_rect)
        screen.blit(normal_pet, pet_rect)

        draw_hud(elapsed)

    elif state == STATE_GAME_OVER:

        screen.blit(happy_pet, pet_rect)

        draw_center_text(
            "Game Over!", 65, title_font, PURPLE
        )

        draw_center_text(
            f"Toys caught: {catches}",
            150, font
        )

        draw_center_text(
            f"Survival time: {previous_time:.1f} seconds",
            200, font
        )

        draw_center_text(
            "Your pet had so much fun!",
            265, small_font, GREEN
        )

        draw_center_text(
            "Press ENTER to play again",
            330, small_font
        )

        draw_hud(previous_time)

    pygame.display.flip()

pygame.quit()
