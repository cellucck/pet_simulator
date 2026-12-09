import pygame
import random
import os
import math


# Window and style taken from main hopefully this is easier than the other minigames, sorry
WIDTH, HEIGHT = 1000, 700
pygame.init()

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


class MazeGame:
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Dragon's Maze")
        self.dragon_image = self.load_dragon('practice_code/assets/dragon0.png', (36, 36))
        self.happy_dragon = self.load_dragon('practice_code/assets/dragon_happy.png', (125, 125))
        self.clock = pygame.time.Clock()
        # Five increasingly difficult mazes because I thought it would be too boring to only have one maze, but I also didn't know how to implement Ai to switch up the mazes automatically so I just coded the mazes
        self.LEVEL_SIZES = [
            (9, 7),
            (11, 8),
            (13, 9),
            (15, 10),
            (17, 11)
]

        self.TOTAL_LEVELS = 5

        self.TITLE, self.PLAYING, self.LEVEL_WON, self.FINISHED = range(4)
        self.state = self.TITLE
        self.level = 0
        self.stars = 0

        # Maze wall order: north, east, south, west, lmk if thats too much
        self.DIRECTIONS = [
            (0, -1, 0, 2),
            (1, 0, 1, 3),
            (0, 1, 2, 0),
            (-1, 0, 3, 1)
        ]

        self.maze = []
        self.wall_rects = []
        self.cell_size = 40
        self.maze_rect = pygame.Rect(0, 0, 1, 1)

        # The pet has continuous coordinates for smooth movement
        self.dragon_x = 0.0
        self.dragon_y = 0.0
        self.dragon_radius = 14

        self.dragging = False
        self.last_pointer = None

        self.start_button = pygame.Rect(365, 480, 270, 65)
        self.next_button = pygame.Rect(365, 480, 270, 65)

        self.running = True


    def load_dragon(self, file_path, size):
        try:
            image = pygame.image.load(file_path).convert_alpha()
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




    def make_maze(self, cols, rows):

        cells = [
            [[True, True, True, True] for _ in range(cols)]
            for _ in range(rows)
        ]

        visited = {(0, 0)}
        stack = [(0, 0)]

        while stack:

            x, y = stack[-1]
            choices = []

            for dx, dy, wall, opposite in self.DIRECTIONS:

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


    def build_wall_rects(self):

        result = []
        thickness = 8

        rows = len(self.maze)
        cols = len(self.maze[0])

        for row in range(rows):

            for col in range(cols):

                x = self.maze_rect.left + col * self.cell_size
                y = self.maze_rect.top + row * self.cell_size

                north, east, south, west = self.maze[row][col]

                if north:
                    result.append(
                        pygame.Rect(
                            x, y - thickness // 2,
                            self.cell_size, thickness
                        )
                    )

                if east and not (
                    row == rows - 1 and col == cols - 1
                ):
                    result.append(
                        pygame.Rect(
                            x + self.cell_size - thickness // 2,
                            y, thickness, self.cell_size
                        )
                    )

                if south:
                    result.append(
                        pygame.Rect(
                            x, y + self.cell_size - thickness // 2,
                            self.cell_size, thickness
                        )
                    )

                if west and not (row == 0 and col == 0):
                    result.append(
                        pygame.Rect(
                            x - thickness // 2,
                            y, thickness, self.cell_size
                        )
                    )

        return result


    def setup_level(self, number):

        #global maze, cell_size, maze_rect
        #global dragon_x, dragon_y
        #global wall_rects, dragging, last_pointer

        cols, rows = self.LEVEL_SIZES[number]

        self.maze = self.make_maze(cols, rows)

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

        self.dragon_x = maze_rect.left + cell_size / 2
        self.dragon_y = maze_rect.top + cell_size / 2

        self.wall_rects = self.build_wall_rects()

        self.dragging = False
        self.last_pointer = None


    def start_game(self):

        #global level, stars, state

        self.level = 0
        self.stars = 0

        self.setup_level(self.level)
        self.state = self.PLAYING


    #fixing issues I had with the dragon moving too slow:

    def collides(self, x, y):

        hitbox = pygame.Rect(
            round(x - self.dragon_radius),
            round(y - self.dragon_radius),
            self.dragon_radius * 2,
            self.dragon_radius * 2
        )

        return any(
            hitbox.colliderect(wall)
            for wall in self.wall_rects
        )


    def check_exit(self):

        #global stars, state

        cols = len(self.maze[0])
        rows = len(self.maze)

        exit_x = self.maze_rect.left + (cols - 0.5) * self.cell_size
        exit_y = self.maze_rect.top + (rows - 0.5) * self.cell_size

        if math.hypot(
            self.dragon_x - exit_x,
            self.dragon_y - exit_y
        ) < self.cell_size * 0.32:

            self.stars = max(self.stars, self.level + 1)
            self.state = self.LEVEL_WON


    def move_dragon(self, dx, dy):

        #global dragon_x, dragon_y

        distance = math.hypot(dx, dy)

        # Small movement steps prevent passing through walls.
        steps = max(1, math.ceil(distance / 2))

        step_x = dx / steps
        step_y = dy / steps

        for _ in range(steps):

            # Horizontal movement
            nx = self.dragon_x + step_x
            self.dragon_x = nx
            if not(
                self.maze_rect.left + self.dragon_radius
                <= nx
                <= self.maze_rect.right - self.dragon_radius
            ):
                pass

                #if not self.collides(nx, self.dragon_y):

            # Vertical movement
            ny = self.dragon_y + step_y
            self.dragon_y = ny

            if not(
                self.maze_rect.top + self.dragon_radius
                <= ny
                <= self.maze_rect.bottom - self.dragon_radius
            ):
                break

        self.check_exit()


    #drawing stuff

    def draw_center(self, text, y, selected_font=font, color=DARK):

        image = selected_font.render(
            text, True, color
        )

        self.screen.blit(
            image,
            (WIDTH // 2 - image.get_width() // 2, y)
        )


    def draw_button(self, rect, label):

        pygame.draw.rect(
            self.screen, PALE_BLUE,
            rect, border_radius=15
        )

        pygame.draw.rect(
            self.screen, PURPLE,
            rect, 3, border_radius=15
        )

        image = button_font.render(
            label, True, DARK
        )

        self.screen.blit(
            image,
            image.get_rect(center=rect.center)
        )


    def draw_stars(self):
        #self.screen.blit(
        #    font.render("MAZE STARS", True, DARK)
        #)

        for i in range(self.TOTAL_LEVELS):

            color = GOLD if i < self.stars else GREY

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

            pygame.draw.polygon(self.screen, color, points)

            pygame.draw.polygon(
                self.screen, PURPLE, points, 2
            )


    #needed help with this, used Ai for help with taking the maze code and turning it into a visual because I could do the maze itself just not the pygame part
    def draw_maze(self):

        rows = len(self.maze)
        cols = len(self.maze[0])

        pygame.draw.rect(
            self.screen, FLOOR,
            self.maze_rect, border_radius=8
        )

        for row in range(rows):

            for col in range(cols):

                x = self.maze_rect.left + col * self.cell_size
                y = self.maze_rect.top + row * self.cell_size

                north, east, south, west = self.maze[row][col]

                if north:
                    pygame.draw.line(
                        self.screen, WALL,
                        (x, y),
                        (x + self.cell_size, y), 8
                    )

                if east and not (
                    row == rows - 1 and col == cols - 1
                ):
                    pygame.draw.line(
                        self.screen, WALL,
                        (x + self.cell_size, y),
                        (x + self.cell_size, y + self.cell_size), 8
                    )

                if south:
                    pygame.draw.line(
                        self.screen, WALL,
                        (x, y + self.cell_size),
                        (x + self.cell_size, y + self.cell_size), 8
                    )

                if west and not (row == 0 and col == 0):
                    pygame.draw.line(
                        self.screen, WALL,
                        (x, y),
                        (x, y + self.cell_size), 8
                    )

        # Green entrance
        start = (
            self.maze_rect.left + self.cell_size // 2,
            self.maze_rect.top + self.cell_size // 2
        )

        pygame.draw.circle(
            self.screen, GREEN, start,
            max(6, self.cell_size // 5)
        )

        # Golden exit
        end = (
            round(self.maze_rect.left + (cols - 0.5) * self.cell_size),
            round(self.maze_rect.top + (rows - 0.5) * self.cell_size)
        )

        pygame.draw.circle(
            self.screen, GOLD, end,
            max(8, self.cell_size // 4)
        )

        pygame.draw.circle(
            self.screen, WHITE, end,
            max(3, self.cell_size // 10)
        )

        # Dragon shadow
        pygame.draw.ellipse(
            self.screen, (210, 205, 220),
            (
                round(self.dragon_x - 15),
                round(self.dragon_y + 10),
                30, 9
            )
        )

        # Dragon sprite
        rect = self.dragon_image.get_rect(
            center=(round(self.dragon_x), round(self.dragon_y))
        )

        self.screen.blit(self.dragon_image, rect)


    def draw_title(self):

        self.draw_stars()

        self.draw_center(
            "Dragon's Maze",
            105, title_font, PURPLE
        )

        self.screen.blit(
            self.happy_dragon,
            self.happy_dragon.get_rect(
                center=(WIDTH // 2, 290)
            )
        )

        self.draw_center(
            "Help your pet find the golden exit!",
            390
        )

        self.draw_center(
            "Grab the pet and drag it through the maze.",
            425, small_font
        )

        self.draw_button(self.start_button, "START MAZE")


    def draw_playing(self):

        self.draw_stars()

        self.draw_center(
            f"MAZE {self.level + 1} OF 5",
            72, title_font, PURPLE
        )

        self.draw_maze()

        self.draw_center(
            "GRAB THE PET AND DRAG IT WITH YOUR FINGER OR MOUSE",
            605, small_font
        )


    def draw_level_won(self):

        self.draw_stars()

        self.draw_center(
            "Maze complete!",
            115, title_font, GREEN
        )

        self.screen.blit(
            self.happy_dragon,
            self.happy_dragon.get_rect(
                center=(WIDTH // 2, 300)
            )
        )

        self.draw_center(
            f"You earned star {self.level + 1} of 5!",
            405
        )

        label = (
            "FINISH!"
            if self.level == self.TOTAL_LEVELS - 1
            else "NEXT MAZE"
        )

        self.draw_button(self.next_button, label)


    def draw_finished(self):

        self.draw_stars()

        self.draw_center(
            "YOU DID IT!",
            115, title_font, GREEN
        )

        self.screen.blit(
            self.happy_dragon,
            self.happy_dragon.get_rect(
                center=(WIDTH // 2, 300)
            )
        )

        self.draw_center(
            "You solved all five mazes!",
            405
        )

        self.draw_center(
            "Your dragon is a maze master!",
            440, small_font, PURPLE
        )

        self.draw_button(self.start_button, "PLAY AGAIN")


    #I asked Ai for concept help with level progression because I wasn't exactly sure how to do it I thought it would be more complicated but I didn't actually need Ai help 

    def advance_level(self):

        #global level, state

        if self.level == self.TOTAL_LEVELS - 1:
            self.state = self.FINISHED

        else:
            self.level += 1
            self.setup_level(self.level)
            self.state = self.PLAYING


    def pointer_down(self, pos):

        #global dragging, last_pointer

        if self.state == self.TITLE:

            if self.start_button.collidepoint(pos):
                self.start_game()

            return

        if self.state == self.LEVEL_WON:

            if self.next_button.collidepoint(pos):
                self.advance_level()

            return

        if self.state == self.FINISHED:

            if self.start_button.collidepoint(pos):
                self.start_game()

            return

        if self.state == self.PLAYING:

            # A larger hitbox makes the pet easier to grab.
            dragon_hitbox = pygame.Rect(
                round(self.dragon_x - 35),
                round(self.dragon_y - 35),
                70, 70
            )

            if dragon_hitbox.collidepoint(pos):

                self.dragging = True
                self.last_pointer = pos


    def pointer_move(self, pos):

        #global last_pointer
        
        if self.dragging and self.last_pointer is not None:

            dx = pos[0] - self.last_pointer[0]
            dy = pos[1] - self.last_pointer[1]

            # Increase sensitivity so the dragon responds more closely to the mouse or finger, trust me it was moving slug speed
            sensitivity = 0.05

            self.move_dragon(
                dx * sensitivity,
                dy * sensitivity
            )

            #self.last_pointer = pos


    def pointer_up(self):

        #global dragging, last_pointer

        self.dragging = False
        self.last_pointer = None



    def run(self):
        while self.running is True:

            self.clock.tick(60)

            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    self.running = False

                # Mouse controls
                elif event.type == pygame.MOUSEBUTTONDOWN:

                    if event.button == 1:
                        self.pointer_down(pygame.mouse.get_pos())
                        print('Clicked')

                elif event.type == pygame.MOUSEMOTION:

                    if self.dragging:
                        self.pointer_move(pygame.mouse.get_pos())
                        print('Moving')

                elif event.type == pygame.MOUSEBUTTONUP:

                    if event.button == 1:
                        self.pointer_up()

                # Touchscreen controls- needed Ai help for this portion 
                elif event.type == pygame.FINGERDOWN:

                    self.pos = (
                        int(event.x * WIDTH),
                        int(event.y * HEIGHT)
                    )

                    self.pointer_down(self.pos)

                elif event.type == pygame.FINGERMOTION:

                    self.pos = (
                        int(event.x * WIDTH),
                        int(event.y * HEIGHT)
                    )

                    self.pointer_move(self.pos)

                elif event.type == pygame.FINGERUP:

                    self.pointer_up()

                # Desktop keyboard shortcuts- also needed Ai help for this 
                elif event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_ESCAPE:
                        self.pointer_up()
                        self.state = self.TITLE

                    elif event.key == pygame.K_RETURN:

                        if self.state == self.TITLE:
                            self.start_game()

                        elif self.state == self.LEVEL_WON:
                            self.advance_level()

                        elif self.state == self.FINISHED:
                            self.start_game()

            self.screen.fill(BG)

            if self.state == self.TITLE:
                self.draw_title()

            elif self.state == self.PLAYING:
                self.draw_playing()

            elif self.state == self.LEVEL_WON:
                self.draw_level_won()

            elif self.state == self.FINISHED:
                self.draw_finished()

            pygame.display.flip()



if __name__ == '__main__':
    maze_game = MazeGame()
    maze_game.run()
