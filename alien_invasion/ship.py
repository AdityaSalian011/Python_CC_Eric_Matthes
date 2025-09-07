import pygame

class Ship:
    """A class to manage the ship"""
    def __init__(self, alien_invasion):
        """Initializing ship and it's starting position"""
        self.screen = alien_invasion.screen
        self.ship_setting = alien_invasion.settings

        self.screen_rect = self.screen.get_rect()

        self.image = pygame.image.load('images/ship.bmp')
        self.image_rect = self.image.get_rect()

        ## loading ship at middle bottom of the screen.
        self.image_rect.midbottom = self.screen_rect.midbottom

        ## A flag, if True ship moves to right direction of the screen and vice versa
        self.move_right = False
        self.move_left = False

        self.move_top = False
        self.move_bottom = False

        self.x = float(self.image_rect.x)
        self.y = float(self.image_rect.y)

    def blitme(self):
        """Displaying ship at it's current positon on the screen"""
        self.screen.blit(self.image, self.image_rect)

    def update(self):
        if self.move_right and self.image_rect.right < self.screen_rect.right:
            self.x += self.ship_setting.ship_speed
        if self.move_left and self.image_rect.left > 0:
            self.x -= self.ship_setting.ship_speed
        self.image_rect.x = self.x

        if self.move_top and self.image_rect.top > 0:
            self.y -= self.ship_setting.ship_speed
        if self.move_bottom and self.image_rect.bottom < self.screen_rect.bottom:
            self.y += self.ship_setting.ship_speed
        self.image_rect.y = self.y