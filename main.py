import pygame     # this allows us to use code from the open-source pygame library throughout this file
from constants import *
from player import *
from asteroid import *
from asteroidfield import *
import sys


def main():
    print("Starting Asteroids!")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    
    updateable_group = pygame.sprite.Group()
    drawable_group = pygame.sprite.Group()
    asteroid_group = pygame.sprite.Group()
    shot_group = pygame.sprite.Group()

    Player.containers = (updateable_group, drawable_group)
    Asteroid.containers = (asteroid_group, updateable_group, drawable_group)
    AsteroidField.containers = (updateable_group)
    Shot.containers = (shot_group, updateable_group, drawable_group)
    
    ship = Player((SCREEN_WIDTH /2),(SCREEN_HEIGHT / 2))
    asteroid_f = AsteroidField()
    dt = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        screen.fill("black")
        updateable_group.update(dt)
        for hit in asteroid_group:
            if ship.collision(hit):
                print("Game over!")
                sys.exit()
            
            for shot in shot_group:
                if hit.collision(shot):
                    hit.split()
                    shot.kill()

        
        
        for object in drawable_group:
            object.draw(screen)        
        
        pygame.display.flip()
        dt = clock.tick(60) /1000



if __name__ == "__main__":
    main()
