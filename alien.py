import pygame
from pygame.sprite import Sprite

class Alien(Sprite):
    """a class to represent a single alien in the fleet"""

    def __init__(self, ai_game):
        """Initialize the alien and set it's starting position"""
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        #load alien image and set its rect attribute
        self.image = pygame.image.load('images/alien.bmp')
        self.rect = self.image.get_rect()

        #start each alien near the top left of the screen
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height
        # this puts the alien at a distance equal to his width as x and his height as y

        #store the alien's exact horizontal position
        self.x = float(self.rect.x)

    def check_edges(self):
        """return True if any alien is at the edge of the screen"""
        screen_rect = self.screen.get_rect()
        if self.rect.right >= screen_rect.right or self.rect.left <= 0:
            return True


    def update(self):
        """move the alien right or left"""

        self.x += (self.settings.alien_speed * self.settings.fleet_direction)
        self.rect.x = self.x

