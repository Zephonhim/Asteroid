import sys
import pygame
from constants import *
from logger import *
from circleshape import CircleShape
from player import Player
from asteroidfield import AsteroidField
from asteroid import Asteroid
from shot import Shot

def main():
    print("Starting Asteroids with pygame version: (%s)" % pygame.version.ver )

    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt = 0.02

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Player.containers = (updatable, drawable)

    asteroidfield = AsteroidField()
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        screen.fill("black")

        for item in updatable:
            item.update(dt)
        
        for asteroid in asteroids:
            if (player.position).distance_to(asteroid.position) < player.radius + asteroid.radius:
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        
        for asteroid in asteroids:
            for shot in shots:
                if (shot.position).distance_to(asteroid.position) < shot.radius + asteroid.radius:
                    shot.kill()
                    asteroid.split()
                    log_event("asteroid_shot")

        for item in drawable:
            item.draw(screen)
        
        pygame.display.flip()
        clock.tick(60)
    

if __name__ == "__main__":
    main()