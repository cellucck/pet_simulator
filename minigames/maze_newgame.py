import pygame
import random
import os
import math

pygame.init()

# Window and style taken from main hopefully this is easier than the other minigames, sorry
WIDTH, HEIGHT = 1000, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dragon's Maze")
clock = pygame.time.Clock()

WHITE = (255, 255, 255)
DARK = (85, 70, 95)
PINK = (255, 180, 195)
PALE_BLUE = (225, 241, 250)
PURPLE = (190, 155, 220)
GREEN = (95, 170, 115)
WALL = (115, 94, 137)
FLOOR = (250, 242, 250)
GOLD = (255, 205, 75)
BG = (238, 247, 255)
GREY = (205, 195, 215)

title_font = pygame.font.SysFont("timesnewroman", 48, bold=True)
font = pygame.font.SysFont("timesnewroman", 27)
small_font = pygame.font.SysFont("timesnewroman", 21)
button_font = pygame.font.SysFont("timesnewroman", 28, bold=True)

# Load existing dragon artwork
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "..", "practice_code", "assets")


def load_dragon(filename, size):
    path = os.path.join(ASSETS_DIR, filename)
    try:
        image = pygame.image.load(path).convert_alpha()
        bounds = image.get_bounding_rect()

        if bounds.width and bounds.height:
            image = image.subsurface(bounds).copy()

        return pygame.transform.smoothscale(image, size)

    except (pygame.error, FileNotFoundError):
        image = pygame.Surface(size, pygame.SRCALPHA)
        pygame.draw.circle(
            image, GREEN,
            (size[0] // 2, size[1] // 2),
            size[0] // 2
        )
        pygame.draw.circle(
            image, WHITE,
            (size[0] // 2 + 6, size[1] // 2 - 5), 4
        )
        return image


dragon_image = load_dragon("dragon0.png", (36, 36))
happy_dragon = load_dragon("dragon_happy.png", (125, 125))

# Five increasingly difficult mazes because I thought it would be too boring to only have one maze, but I also didn't know how to implement Ai to switch up the mazes automatically so I just coded the mazes
LEVEL_SIZES = [
    (9, 7),
    (11, 8),
    (13, 9),
    (15, 10),
    (17, 11)
]

TOTAL_LEVELS = 5

TITLE, PLAYING, LEVEL_WON, FINISHED = range(4)
state = TITLE
level = 0
stars = 0

# Maze wall order: north, east, south, west, lmk if thats too much
DIRECTIONS = [
    (0, -1, 0, 2),
    (1, 0, 1, 3),
    (0, 1, 2, 0),
    (-1, 0, 3, 1)
]

maze = []
wall_rects = []
cell_size = 40
maze_rect = pygame.Rect(0, 0, 1, 1)

# The pet has continuous coordinates for smooth movement
dragon_x = 0.0
dragon_y = 0.0
dragon_radius = 14

dragging = False
last_pointer = None

start_button = pygame.Rect(365, 480, 270, 65)
next_button = pygame.Rect(365, 480, 270, 65)




def make_maze(cols, rows):

    cells = [
        [[True, True, True, True] for _ in range(cols)]
        for _ in range(rows)
    ]

    visited = {(0, 0)}
    stack = [(0, 0)]

    while stack:

        x, y = stack[-1]
        choices = []

        for dx, dy, wall, opposite in DIRECTIONS:

            nx = x + dx
            ny = y + dy

            if (
                0 <= nx < cols
                and 0 <= ny < rows
                and (nx, ny) not in visited
            ):
                choices.append(
                    (nx, ny, wall, opposite)
                )

        if not choices:
            stack.pop()
            continue

        nx, ny, wall, opposite = random.choice(choices)

        cells[y][x][wall] = False
        cells[ny][nx][opposite] = False

        visited.add((nx, ny))
        stack.append((nx, ny))

    # Entrance and exit
    cells[0][0][3] = False
    cells[rows - 1][cols - 1][1] = False

    return cells


def build_wall_rects():

    result = []
    thickness = 8

    rows = len(maze)
    cols = len(maze[0])

    for row in range(rows):

        for col in range(cols):

            x = maze_rect.left + col * cell_size
            y = maze_rect.top + row * cell_size

            north, east, south, west = maze[row][col]

            if north:
                result.append(
                    pygame.Rect(
                        x, y - thickness // 2,
                        cell_size, thickness
                    )
                )

            if east and not (
                row == rows - 1 and col == cols - 1
            ):
                result.append(
                    pygame.Rect(
                        x + cell_size - thickness // 2,
                        y, thickness, cell_size
                    )
                )

            if south:
                result.append(
                    pygame.Rect(
                        x, y + cell_size - thickness // 2,
                        cell_size, thickness
                    )
                )

            if west and not (row == 0 and col == 0):
                result.append(
                    pygame.Rect(
                        x - thickness // 2,
                        y, thickness, cell_size
                    )
                )

    return result


def setup_level(number):

    global maze, cell_size, maze_rect
    global dragon_x, dragon_y
    global wall_rects, dragging, last_pointer

    cols, rows = LEVEL_SIZES[number]

    maze = make_maze(cols, rows)

    cell_size = min(
        850 // cols,
        445 // rows
    )

    maze_width = cols * cell_size
    maze_height = rows * cell_size

    maze_rect = pygame.Rect(
        (WIDTH - maze_width) // 2,
        135 + (445 - maze_height) // 2,
        maze_width,
        maze_height
    )

    dragon_x = maze_rect.left + cell_size / 2
    dragon_y = maze_rect.top + cell_size / 2

    wall_rects = build_wall_rects()

    dragging = False
    last_pointer = None


def start_game():

    global level, stars, state

    level = 0
    stars = 0

    setup_level(level)
    state = PLAYING


#fixing issues I had with the dragon moving too slow:

def collides(x, y):

    hitbox = pygame.Rect(
        round(x - dragon_radius),
        round(y - dragon_radius),
        dragon_radius * 2,
        dragon_radius * 2
    )

    return any(
        hitbox.colliderect(wall)
        for wall in wall_rects
    )


def check_exit():

    global stars, state

    cols = len(maze[0])
    rows = len(maze)

    exit_x = maze_rect.left + (cols - 0.5) * cell_size
    exit_y = maze_rect.top + (rows - 0.5) * cell_size

    if math.hypot(
        dragon_x - exit_x,
        dragon_y - exit_y
    ) < cell_size * 0.32:

        stars = max(stars, level + 1)
        state = LEVEL_WON


def move_dragon(dx, dy):

    global dragon_x, dragon_y

    distance = math.hypot(dx, dy)

    # Small movement steps prevent passing through walls.
    steps = max(1, math.ceil(distance / 2))

    step_x = dx / steps
    step_y = dy / steps

    for _ in range(steps):

        # Horizontal movement
        nx = dragon_x + step_x

        if (
            maze_rect.left + dragon_radius
            <= nx
            <= maze_rect.right - dragon_radius
        ):

            if not collides(nx, dragon_y):
                dragon_x = nx

        # Vertical movement
        ny = dragon_y + step_y

        if (
            maze_rect.top + dragon_radius
            <= ny
            <= maze_rect.bottom - dragon_radius
        ):

            if not collides(dragon_x, ny):
                dragon_y = ny

    check_exit()


#drawing stuff

def draw_center(text, y, selected_font=font, color=DARK):

    image = selected_font.render(
        text, True, color
    )

    screen.blit(
        image,
        (WIDTH // 2 - image.get_width() // 2, y)
    )


def draw_button(rect, label):

    pygame.draw.rect(
        screen, PALE_BLUE,
        rect, border_radius=15
    )

    pygame.draw.rect(
        screen, PURPLE,
        rect, 3, border_radius=15
    )

    image = button_font.render(
        label, True, DARK
    )

    screen.blit(
        image,
        image.get_rect(center=rect.center)
    )


def draw_stars():

    screen.blit(
        font.render("MAZE STARS", True, DARK),
        (28, 20)
    )

    for i in range(TOTAL_LEVELS):

        color = GOLD if i < stars else GREY

        # Had trouble making a five-pointed star this is like the fourth attempt
        center_x = 270 + i * 65
        center_y = 38

        points = []

        for point in range(10):

            angle = -math.pi / 2 + point * math.pi / 5 #bringing in math.pi for this one folks

            radius = 22 if point % 2 == 0 else 10

            x = center_x + math.cos(angle) * radius
            y = center_y + math.sin(angle) * radius

            points.append((int(x), int(y)))

        pygame.draw.polygon(screen, color, points)

        pygame.draw.polygon(
            screen, PURPLE, points, 2
        )


#needed help with this, used Ai for help with taking the maze code and turning it into a visual because I could do the maze itself just not the pygame part
def draw_maze():

    rows = len(maze)
    cols = len(maze[0])

    pygame.draw.rect(
        screen, FLOOR,
        maze_rect, border_radius=8
    )

    for row in range(rows):

        for col in range(cols):

            x = maze_rect.left + col * cell_size
            y = maze_rect.top + row * cell_size

            north, east, south, west = maze[row][col]

            if north:
                pygame.draw.line(
                    screen, WALL,
                    (x, y),
                    (x + cell_size, y), 8
                )

            if east and not (
                row == rows - 1 and col == cols - 1
            ):
                pygame.draw.line(
                    screen, WALL,
                    (x + cell_size, y),
                    (x + cell_size, y + cell_size), 8
                )

            if south:
                pygame.draw.line(
                    screen, WALL,
                    (x, y + cell_size),
                    (x + cell_size, y + cell_size), 8
                )

            if west and not (row == 0 and col == 0):
                pygame.draw.line(
                    screen, WALL,
                    (x, y),
                    (x, y + cell_size), 8
                )

    # Green entrance
    start = (
        maze_rect.left + cell_size // 2,
        maze_rect.top + cell_size // 2
    )

    pygame.draw.circle(
        screen, GREEN, start,
        max(6, cell_size // 5)
    )

    # Golden exit
    end = (
        round(maze_rect.left + (cols - 0.5) * cell_size),
        round(maze_rect.top + (rows - 0.5) * cell_size)
    )

    pygame.draw.circle(
        screen, GOLD, end,
        max(8, cell_size // 4)
    )

    pygame.draw.circle(
        screen, WHITE, end,
        max(3, cell_size // 10)
    )

    # Dragon shadow
    pygame.draw.ellipse(
        screen, (210, 205, 220),
        (
            round(dragon_x - 15),
            round(dragon_y + 10),
            30, 9
        )
    )

    # Dragon sprite
    rect = dragon_image.get_rect(
        center=(round(dragon_x), round(dragon_y))
    )

    screen.blit(dragon_image, rect)


def draw_title():

    draw_stars()

    draw_center(
        "Dragon's Maze",
        105, title_font, PURPLE
    )

    screen.blit(
        happy_dragon,
        happy_dragon.get_rect(
            center=(WIDTH // 2, 290)
        )
    )

    draw_center(
        "Help your pet find the golden exit!",
        390
    )

    draw_center(
        "Grab the pet and drag it through the maze.",
        425, small_font
    )

    draw_button(start_button, "START MAZE")


def draw_playing():

    draw_stars()

    draw_center(
        f"MAZE {level + 1} OF 5",
        72, title_font, PURPLE
    )

    draw_maze()

    draw_center(
        "GRAB THE PET AND DRAG IT WITH YOUR FINGER OR MOUSE",
        605, small_font
    )


def draw_level_won():

    draw_stars()

    draw_center(
        "Maze complete!",
        115, title_font, GREEN
    )

    screen.blit(
        happy_dragon,
        happy_dragon.get_rect(
            center=(WIDTH // 2, 300)
        )
    )

    draw_center(
        f"You earned star {level + 1} of 5!",
        405
    )

    label = (
        "FINISH!"
        if level == TOTAL_LEVELS - 1
        else "NEXT MAZE"
    )

    draw_button(next_button, label)


def draw_finished():

    draw_stars()

    draw_center(
        "YOU DID IT!",
        115, title_font, GREEN
    )

    screen.blit(
        happy_dragon,
        happy_dragon.get_rect(
            center=(WIDTH // 2, 300)
        )
    )

    draw_center(
        "You solved all five mazes!",
        405
    )

    draw_center(
        "Your dragon is a maze master!",
        440, small_font, PURPLE
    )

    draw_button(start_button, "PLAY AGAIN")


#I asked Ai for concept help with level progression because I wasn't exactly sure how to do it I thought it would be more complicated but I didn't actually need Ai help 

def advance_level():

    global level, state

    if level == TOTAL_LEVELS - 1:
        state = FINISHED

    else:
        level += 1
        setup_level(level)
        state = PLAYING


def pointer_down(pos):

    global dragging, last_pointer

    if state == TITLE:

        if start_button.collidepoint(pos):
            start_game()

        return

    if state == LEVEL_WON:

        if next_button.collidepoint(pos):
            advance_level()

        return

    if state == FINISHED:

        if start_button.collidepoint(pos):
            start_game()

        return

    if state == PLAYING:

        # A larger hitbox makes the pet easier to grab.
        dragon_hitbox = pygame.Rect(
            round(dragon_x - 35),
            round(dragon_y - 35),
            70, 70
        )

        if dragon_hitbox.collidepoint(pos):

            dragging = True
            last_pointer = pos


def pointer_move(pos):

    global last_pointer

    if dragging and last_pointer is not None:

        dx = pos[0] - last_pointer[0]
        dy = pos[1] - last_pointer[1]

        # Increase sensitivity so the dragon responds more closely to the mouse or finger, trust me it was moving slug speed
        sensitivity = 1.6

        move_dragon(
            dx * sensitivity,
            dy * sensitivity
        )

        last_pointer = pos


def pointer_up():

    global dragging, last_pointer

    dragging = False
    last_pointer = None


running = True

while running:

    clock.tick(60)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Mouse controls
        elif event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:
                pointer_down(event.pos)

        elif event.type == pygame.MOUSEMOTION:

            if dragging:
                pointer_move(event.pos)

        elif event.type == pygame.MOUSEBUTTONUP:

            if event.button == 1:
                pointer_up()

        # Touchscreen controls- needed Ai help for this portion 
        elif event.type == pygame.FINGERDOWN:

            pos = (
                int(event.x * WIDTH),
                int(event.y * HEIGHT)
            )

            pointer_down(pos)

        elif event.type == pygame.FINGERMOTION:

            pos = (
                int(event.x * WIDTH),
                int(event.y * HEIGHT)
            )

            pointer_move(pos)

        elif event.type == pygame.FINGERUP:

            pointer_up()

        # Desktop keyboard shortcuts- also needed Ai help for this 
        elif event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                pointer_up()
                state = TITLE

            elif event.key == pygame.K_RETURN:

                if state == TITLE:
                    start_game()

                elif state == LEVEL_WON:
                    advance_level()

                elif state == FINISHED:
                    start_game()

    screen.fill(BG)

    if state == TITLE:
        draw_title()

    elif state == PLAYING:
        draw_playing()

    elif state == LEVEL_WON:
        draw_level_won()

    elif state == FINISHED:
        draw_finished()

    pygame.display.flip()

pygame.quit()

