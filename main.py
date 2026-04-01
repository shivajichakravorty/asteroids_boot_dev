import os

from player import Player
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = '1'
from logger import log_state
from constants import *
import pygame

def main():
    print("Starting Asteroids")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)


    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            pass
        screen.fill((0, 0, 0))
        pygame.key.get_pressed()
        player.update(dt)
        player.draw(screen)

        pygame.display.flip()
        log_state()
        clock.tick(60)
        dt = clock.tick(60) / 1000.0

        


if __name__ == "__main__":
    main()
