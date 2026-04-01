import os
import sys

from asteroid import Asteroid
from player import Player
from shot import Shot
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = '1'
from logger import log_state
from constants import *
import pygame
from asteroidfield import AsteroidField
from logger import log_event

def main():
    print("Starting Asteroids")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = (updatable,)
    asteroid_field = AsteroidField()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            pass
        screen.fill((0, 0, 0))
        pygame.key.get_pressed()
        updatable.update(dt)
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        for obj in drawable:
            obj.draw(screen)

        pygame.display.flip()
        log_state()
        clock.tick(60)
        dt = clock.tick(60) / 1000.0

        


if __name__ == "__main__":
    main()
