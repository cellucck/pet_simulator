
import pygame
import random

pygame.init()

WIDTH, HEIGHT = 1000, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pet Bath Time")
clock = pygame.time.Clock()

WHITE = (255, 255, 255)
PINK = (255, 180, 195)
BLUE = (100, 185, 230)
DARK = (90, 75, 100)
PALE_BLUE = (205, 235, 250)
PURPLE = (220, 185, 245)
GREEN = (80, 165, 115)

title_font = pygame.font.SysFont("timesnewroman", 42, bold=True)
font = pygame.font.SysFont("timesnewroman", 25)
button_font = pygame.font.SysFont("timesnewroman", 27, bold=True)

happy_path = r"C:\Users\sophi\Downloads\Pet_blink_happy.png"
sad_path = r"C:\Users\sophi\Downloads\Untitled_Artwork 3.png"


def load_pet(path):
    image = pygame.image.load(path).convert_alpha()
    return pygame.transform.smoothscale(image, (390, 390))


happy_pet = load_pet(happy_path)
sad_pet = load_pet(sad_path)

pet_rect = pygame.Rect(305, 205, 390, 390)

SOAP = "soap"
WATER = "water"

tool = SOAP
soap_amount = 0
rinse_amount = 0
MAX_AMOUNT = 100

bubbles = []
mouse_held = False
finished = False
running = True

soap_button = pygame.Rect(80, 615, 220, 55)
water_button = pygame.Rect(700, 615, 220, 55)


def draw_background():
    screen.fill((235, 246, 255))

    for x in range(0, WIDTH, 80):
        pygame.draw.line(
            screen, (220, 235, 245),
            (x, 0), (x, HEIGHT), 2
        )

    for y in range(0, HEIGHT, 80):
        pygame.draw.line(
            screen, (220, 235, 245),
            (0, y), (WIDTH, y), 2
        )

    pygame.draw.rect(
        screen, (220, 235, 245),
        (0, 590, WIDTH, 110)
    )


def draw_bathtub():
    pygame.draw.ellipse(
        screen, WHITE,
        (210, 445, 580, 175)
    )

    pygame.draw.rect(
        screen, (235, 245, 255),
        (220, 485, 560, 105),
        border_radius=35
    )

    pygame.draw.rect(
        screen, (150, 205, 235),
        (220, 485, 560, 105),
        5, border_radius=35
    )

    pygame.draw.ellipse(
        screen, PALE_BLUE,
        (230, 465, 540, 95)
    )

    pygame.draw.ellipse(
        screen, WHITE,
        (210, 450, 580, 65)
    )

    pygame.draw.ellipse(
        screen, (150, 205, 235),
        (210, 450, 580, 65), 5
    )


def draw_bubbles():
    for bubble in bubbles:
        x, y, radius = bubble

        pygame.draw.circle(
            screen, (245, 225, 255),
            (int(x), int(y)), radius
        )

        pygame.draw.circle(
            screen, WHITE,
            (int(x - radius / 3), int(y - radius / 3)),
            max(2, radius // 4)
        )

        pygame.draw.circle(
            screen, PURPLE,
            (int(x), int(y)), radius, 2
        )


def draw_button(rect, color, text, selected):
    pygame.draw.rect(
        screen, color, rect,
        border_radius=15
    )

    border_color = DARK if selected else WHITE

    pygame.draw.rect(
        screen, border_color, rect,
        3, border_radius=15
    )

    label = button_font.render(text, True, DARK)

    screen.blit(
        label,
        (
            rect.centerx - label.get_width() // 2,
            rect.centery - label.get_height() // 2
        )
    )


def draw_progress_bar(x, y, amount, color):
    pygame.draw.rect(
        screen, WHITE,
        (x, y, 250, 22),
        border_radius=11
    )

    if amount > 0:
        pygame.draw.rect(
            screen, color,
            (x, y, int(250 * amount / MAX_AMOUNT), 22),
            border_radius=11
        )

    pygame.draw.rect(
        screen, DARK,
        (x, y, 250, 22),
        2, border_radius=11
    )


def draw_soap_tool(mx, my):
    pygame.draw.rect(
        screen, PINK,
        (mx - 28, my - 18, 56, 36),
        border_radius=10
    )

    pygame.draw.rect(
        screen, WHITE,
        (mx - 28, my - 18, 56, 36),
        3, border_radius=10
    )


def draw_water_tool(mx, my):
    pygame.draw.line(
        screen, DARK,
        (mx, my + 25),
        (mx + 15, my - 5), 9
    )

    pygame.draw.ellipse(
        screen, (180, 195, 210),
        (mx - 35, my - 25, 65, 30)
    )

    pygame.draw.ellipse(
        screen, BLUE,
        (mx - 35, my - 25, 65, 30), 3
    )

    for i in range(5):
        dx = -20 + i * 10

        pygame.draw.circle(
            screen, BLUE,
            (mx + dx, my + 25 + (i % 2) * 8), 3
        )


def reset_game():
    global soap_amount, rinse_amount, bubbles
    global finished, tool, mouse_held

    soap_amount = 0
    rinse_amount = 0
    bubbles = []
    finished = False
    tool = SOAP
    mouse_held = False


while running:
    clock.tick(60)
    mx, my = pygame.mouse.get_pos()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                reset_game()

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

            if soap_button.collidepoint(event.pos):
                tool = SOAP
                mouse_held = False

            elif water_button.collidepoint(event.pos):
                if soap_amount >= MAX_AMOUNT:
                    tool = WATER
                mouse_held = False

            else:
                mouse_held = True

        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            mouse_held = False

    if mouse_held and not finished and pet_rect.collidepoint(mx, my):

        if tool == SOAP and soap_amount < MAX_AMOUNT:
            soap_amount = min(
                MAX_AMOUNT,
                soap_amount + 0.3
            )

            if random.random() < 0.3:
                bubbles.append([
                    mx + random.randint(-35, 35),
                    my + random.randint(-35, 35),
                    random.randint(9, 18)
                ])

        elif tool == WATER and soap_amount >= MAX_AMOUNT:
            rinse_amount = min(
                MAX_AMOUNT,
                rinse_amount + 0.4
            )

            if bubbles and random.random() < 0.5:
                bubbles.pop(random.randrange(len(bubbles)))

    if soap_amount >= MAX_AMOUNT and rinse_amount >= MAX_AMOUNT:
        finished = True

    draw_background()
    draw_bathtub()

    if finished:
        screen.blit(happy_pet, pet_rect)
    else:
        screen.blit(sad_pet, pet_rect)

    draw_bubbles()

    if finished:
        instruction = "Your pet is all clean!"
    elif tool == SOAP:
        instruction = "Drag your mouse to wash your pet!"
    elif soap_amount < MAX_AMOUNT:
        instruction = "Soap your pet first!"
    else:
        instruction = "Drag your mouse to rinse your pet!"

    instruction_text = font.render(
        instruction, True, DARK
    )

    screen.blit(
        instruction_text,
        (
            WIDTH // 2 - instruction_text.get_width() // 2,
            85
        )
    )

    draw_progress_bar(80, 160, soap_amount, PINK)
    draw_progress_bar(670, 160, rinse_amount, BLUE)

    draw_button(
        soap_button, PINK, "SOAP", tool == SOAP
    )

    draw_button(
        water_button, BLUE, "WATER", tool == WATER
    )

    if mouse_held:
        if tool == SOAP:
            draw_soap_tool(mx, my)
        else:
            draw_water_tool(mx, my)

    if finished:
        message = title_font.render(
            "All clean!", True, GREEN
        )

        screen.blit(
            message,
            (
                WIDTH // 2 - message.get_width() // 2,
                115
            )
        )

        restart = font.render(
            "Press R to play again!",
            True, DARK
        )

        screen.blit(
            restart,
            (
                WIDTH // 2 - restart.get_width() // 2,
                660
            )
        )

    pygame.display.flip()

pygame.quit()

