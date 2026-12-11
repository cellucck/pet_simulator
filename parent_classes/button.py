import pygame

class Button:
    '''
    Construct Button Class which takes an input arguements and creates a drawable
    pygame rect for display and user GUI interaction. Buttons can be dyanmic or static, 
    rounded or sharp on the corners, and can have an action that affects the game
    '''
    def __init__(self, text, x, y, width, height, normal_color,
                 hover_color, font_color, rounded=False, status=False, action=None):
        '''
        Intizialize Button appearance and functionality

        Arguments
        text : str: The lettering the button will display
        x, y : int :  starting coordinates for the button rect
        width, height : int : size indicators
        normal_color, hover_color : str : resting and hovering color
        status : bool : True if a Pet Status button, False if not
        action : function call : what function the button class if pressed
        '''
        pygame.init()
        self.text = text
        self.rect = pygame.Rect(x, y, width, height)
        self.font = pygame.font.SysFont('Comic Sans', 24)
        self.rounded = rounded

        # Color options
        self.normal_color = normal_color
        self.hover_color = hover_color
        self.font_color = font_color

        # Actively displayed button color
        self.color = normal_color

        # action that the button performs when clicked
        self.action = action

        # True if button is a status button for the pet
        self.status: bool = status

        # Writes button text on top for status buttons,
        # and in the center for non-status buttons
        if self.status is False:
            self.text_surf = self.font.render(text, True, self.font_color)
            self.text_rect = self.text_surf.get_rect(center=self.rect.center)
        else:
            self.text_surf = self.font.render(text, True, self.font_color)
            self.text_rect = self.text_surf.get_rect(midtop=self.rect.midtop)

    def get_pos(self):
        return (self.rect[0], self.rect[1])

    def get_color(self):
        '''Return current button color'''
        return self.color

    def set_color(self, new_color):
        '''Set current button color to arg: new_color'''
        self.color = new_color

    def draw(self, surface):
        '''draw button_rect and write text on button surface'''
        if self.rounded is True:
            pygame.draw.rect(surface, self.color, self.rect, border_radius=15)
            surface.blit(self.text_surf, self.text_rect)
        else:
            pygame.draw.rect(surface, self.color, self.rect)
            surface.blit(self.text_surf, self.text_rect)

    def update(self, event, scene):
        '''Detect User Mouse Position and update self.color if hovering'''
        mouse_pos = pygame.mouse.get_pos()

        # Hover effect
        if self.rect.collidepoint(mouse_pos):
            self.set_color(self.hover_color)

            # Checks for mouse clicks ONLY if
            # cursor is hovering over button
            if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                if self.action:
                    self.action(scene)
        else:
            self.color = self.normal_color

    def get_rect(self):
        return self.rect

    def change_length(self, new_length):
        '''
        Changes the length to passed new_length arg.
        Used for changing the length of status bars in home.py
        '''
        x = self.rect[0]
        y = self.rect[1]
        width =  new_length
        height = self.rect[3]
        self.rect = pygame.Rect(x, y, width, height)
        