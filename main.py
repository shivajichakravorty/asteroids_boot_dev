import os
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

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            pass
        screen.fill((0, 0, 0))
        pygame.display.flip()



if __name__ == "__main__":
    main()
