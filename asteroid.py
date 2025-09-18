import pygame
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS
import random

class Asteroid(CircleShape):
    def __init__(self,x,y,radius):
        super().__init__(x,y,radius)

    def draw(self, screen):
        return pygame.draw.circle(screen,"white",self.position,self.radius, 2)
    
    def update(self,dt):
        self.position += (self.velocity * dt)
        
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        new_angle1 = random.uniform(20,50)
        new_angle2 = random.uniform(20,50)
        new_direction1 = self.velocity.rotate(new_angle1)
        new_direction2 = self.velocity.rotate(-new_angle1)
        oldradius = self.radius - ASTEROID_MIN_RADIUS
        new_asteroid1 = Asteroid(self.position.x,self.position.y,oldradius)
        new_asteroid2 = Asteroid(self.position.x,self.position.y,oldradius)
        new_asteroid1.velocity = new_direction1
        new_asteroid2.velocity = new_direction2