import pygame
import sys

## 12-1. Blue Sky:
class CustomGame:
    def __init__(self):
        pygame.init()
        self.time = pygame.time.Clock()

        self.screen = pygame.display.set_mode((720,540))
        pygame.display.set_caption('Custom Alien Game.')
        self.screen_rect = self.screen.get_rect()

        self.bg_color = (100,0,0)
        self.image = pygame.image.load('images/sprite.png')
        self.rect = self.image.get_rect()
        self.rect.center = self.screen_rect.center

    def run_game(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()

            self.screen.fill(self.bg_color)
            self.screen.blit(self.image, self.rect)
            pygame.display.flip()

            self.time.tick(60)


if __name__ == '__main__':
    cg = CustomGame()
    cg.run_game()