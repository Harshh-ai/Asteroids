import pygame
from logger import log_state,log_event
from player import Player
import sys
from constants import SCREEN_HEIGHT,SCREEN_WIDTH
from asteroids import Asteroids
from asteroidfield import AsteroidField
from shot import Shot
def main():
    pygame.init()
    screen=pygame.display.set_mode((SCREEN_WIDTH , SCREEN_HEIGHT))
    #print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    #print(f"Screen width: {SCREEN_WIDTH}")
    #print(f"Screen height: {SCREEN_HEIGHT}")
    clock= pygame.time.Clock()
    dt=0
    x=SCREEN_WIDTH/2
    y=SCREEN_HEIGHT/2
    shots=pygame.sprite.Group()
    
    updatable=pygame.sprite.Group()
    drawable=pygame.sprite.Group()
    Shot.containers=(shots,updatable,drawable)
    Player.containers=(updatable,drawable)
    asteroids=pygame.sprite.Group()
    Asteroids.containers=(asteroids,updatable,drawable)
    AsteroidField.containers=(updatable)
    Astfld=AsteroidField()
    player=Player(x,y)
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                return
        dt=clock.tick(60)/1000
        updatable.update(dt)
        for astr in asteroids:
            for shot in shots:
                if (astr.collides_with(shot)):
                    log_event("asteroid_shot")
                    astr.split()
                    shot.kill()
        for astr in asteroids:
            if (astr.collides_with(player)):
                log_event("player_hit")
                print("Game over")
                sys.exit()
        screen.fill("black")
        for dr in drawable:
            dr.draw(screen)
        pygame.display.flip()
        
        
if __name__ == "__main__":
    main()
