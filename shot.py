from circleshape import CircleShape
import pygame
from constants import LINE_WIDTH,SHOT_RADIUS

class Shot(CircleShape):
    def __init__(self, x, y, velocity):
        super().__init__(x,y, SHOT_RADIUS)
        self.velocity = velocity

    def draw(self,screen):
        pygame.draw.circle(screen,"red",(self.position.x, self.position.y),SHOT_RADIUS,LINE_WIDTH)

    def update(self,dt):
        self.position += self.velocity * dt