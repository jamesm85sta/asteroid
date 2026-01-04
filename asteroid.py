import pygame, random

from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self,x,y,radius):
        super().__init__(x,y,radius)

    def draw(self, surface,color ="white",):
        pygame.draw.circle(surface,color,self.position,self.radius,LINE_WIDTH)

    def update(self,dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20,50)
        aster1_velocity = self.velocity.rotate(angle)
        aster2_velocity = self.velocity.rotate(-1*angle)
        aster_rad = self.radius - ASTEROID_MIN_RADIUS
        aster1 = Asteroid(self.position[0],self.position[1],aster_rad)
        aster1.velocity = aster1_velocity*1.2
        aster2 = Asteroid(self.position[0], self.position[1],aster_rad)
        aster2.velocity = aster2_velocity*1.2








