import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, __FPS__, PLAYER_SHOOT_COOLDOWN_SECONDS
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

import sys

def main():
    print("Starting Asteroids with pygame version:", pygame.version.ver)
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    # Init pygame
    pygame.init()

    # Create the display mode
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    # Init Delta Time
    clock = pygame.time.Clock()
    dt = 0

    # Init Unit Groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = (updatable)
    Shot.containers = (updatable, drawable, shots)
    
    # Init the Player model
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, 0)
    asteroidField = AsteroidField()

    # Initialize the Game Loop
    while(True):
        log_state()

        # Listen for Quit Event
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
    
        # Change the color to black and refresh the screen
        screen.fill("black")
        
        # player.draw(screen)
        
        # Update all updatable instances
        updatable.update(dt)

        for asUnit in asteroids:
            if asUnit.collides_with(player):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()

            for shotUnit in shots:
                if asUnit.collides_with(shotUnit):
                    log_event("asteroid_shot")
                    shotUnit.kill()
                    asUnit.split()

        # Draw all drawable instances
        for drUnit in drawable:
            drUnit.draw(screen)

        # Store the DT from the starting of the application
        dt = clock.tick(__FPS__) / 1000

        pygame.display.flip()

    
if __name__ == "__main__":
    main()
