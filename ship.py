import pygame
from pygame.sprite import Sprite

class Ship(Sprite):
    """a class to manage the ship"""

    def __init__(self, ai_game):
        """initialize the ship and set starting position"""

        super().__init__()

        self.settings = ai_game.settings
        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()

        #load the ship image and get its rect(angle)
        self.image = pygame.image.load('images/ship.bmp')
        self.rect = self.image.get_rect()

        #Start each new ship at the bottom center of screen
        self.rect.midbottom = self.screen_rect.midbottom
        #puts the midbottom of image rect in THE MIDBOTTOM OF THE SCREEN RECT

        #store value for ship horizontal position
        self.x = float(self.rect.x)

        #movement flags
        self.moving_right = False
        self.moving_left = False

    def blitme(self):
        """draw ship at its current location"""
        self.screen.blit(self.image, self.rect) #blit draws to the screen

    def update(self):
        """update the ship's position"""
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed
        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed

        #update position based on self.x
        self.rect.x = self.x

    def center_ship(self):
        """center the ship on the screen"""
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)








#rect is the position / hitbox of the image
#rect.left is the x of the left of the rect