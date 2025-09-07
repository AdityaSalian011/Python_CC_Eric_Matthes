import pygame
import sys

from settings import Settings
from ship import Ship

class AlienInvasion:
    """An overall code for our Alien Invasion project"""
    def __init__(self):
        """Initializing our game."""
        pygame.init()
        self.time = pygame.time.Clock()

        ## extracting settings of game from Settings class from setting module.
        self.settings = Settings()
        self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption('Alien Invasion')

        ## Initializing our ship.
        self.ship = Ship(self)

    def run_game(self):
        """An infinitely running loop, updating gaming properties."""
        while True:
            self._check_events()
            self.ship.update()

            self._update_screen()

            ## Makes sure our each loop runs for atleast 60 frames per seconds.
            self.time.tick(self.settings.fps)

    def _check_events(self):
        """A helper method that checks for specific user input in game"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._keydown_event(event)
            elif event.type == pygame.KEYUP:
                self._keyup_event(event)

    def _update_screen(self):
        """A helper method that updates our pygame screen every loop"""
        ## changes bg color
        self.screen.fill(self.settings.bg_color)

        ## displays ship on the midbottom of the screen
        self.ship.blitme()

        ## updates display every loop
        pygame.display.flip()

    def _keydown_event(self, event):
        """Responds to key pressing event"""
        if event.key == pygame.K_RIGHT:
            self.ship.move_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.move_left = True
        elif event.key == pygame.K_UP:
            self.ship.move_top = True
        elif event.key == pygame.K_DOWN:
            self.ship.move_bottom = True
        elif event.key == pygame.K_q:
            sys.exit()

    def _keyup_event(self, event):
        """Responds to key release event"""
        if event.key == pygame.K_RIGHT:
            self.ship.move_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.move_left = False
        elif event.key == pygame.K_UP:
            self.ship.move_top = False
        elif event.key == pygame.K_DOWN:
            self.ship.move_bottom = False

if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()