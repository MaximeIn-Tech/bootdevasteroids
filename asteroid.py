import pygame
import random
from logger import log_event
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += dt * self.velocity

    def split(self):
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        random_angle = random.uniform(20, 50)
        first_split_vector = self.velocity.rotate(random_angle) * 1.2
        second_split_vector = self.velocity.rotate(-random_angle) * 1.2
        asteroid1 = Asteroid(
            self.position.x, self.position.y, (self.radius - ASTEROID_MIN_RADIUS)
        )
        asteroid2 = Asteroid(
            self.position.x, self.position.y, (self.radius - ASTEROID_MIN_RADIUS)
        )

        asteroid1.velocity = first_split_vector

        asteroid2.velocity = second_split_vector
