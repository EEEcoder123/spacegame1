import pygame
import random
from logger import *
from circleshape import CircleShape
from constants import *

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
    
    def draw(self,screen):
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)

    def update(self,dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <+ ASTEROID_MIN_RADIUS:
            return 
        else:
            log_event("asteroid_split")
            randomangle = random.uniform(20,50)
            newvec1 = self.velocity.rotate(randomangle)
            newvec2 = self.velocity.rotate(-randomangle)
            newrad = self.radius - ASTEROID_MIN_RADIUS
            newast1 = Asteroid(self.position.x,self.position.y,newrad)
            newast2 = Asteroid(self.position.x,self.position.y,newrad)
            newast1.velocity = newvec1 * 1.2
            newast2.velocity = newvec2 * 1.2

