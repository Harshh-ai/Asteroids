import pygame
from constants import LINE_WIDTH,ASTEROID_MIN_RADIUS
import random
from logger import log_event
from circleshape import CircleShape
class Asteroids(CircleShape):
    def __init__(self,x,y,radius):
        super().__init__(x,y,radius)
    def draw(self,screen):
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)
    def update(self,dt):
        self.position+=(self.velocity*dt)
    def split(self):
        self.kill()
        if (self.radius<=ASTEROID_MIN_RADIUS):
            return 
        else:
            log_event("asteroid_split")
            angle=random.uniform(20,50)
            new_vec=self.velocity.rotate(angle)
            new_vec_2=self.velocity.rotate(-angle)
            smaller_rad=self.radius-ASTEROID_MIN_RADIUS
            astr1=Asteroids(self.position.x,self.position.y,smaller_rad)
            astr2=Asteroids(self.position.x,self.position.y,smaller_rad)
            astr1.velocity=new_vec*1.2
            astr2.velocity=new_vec_2*1.2
            
