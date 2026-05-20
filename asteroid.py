import pygame
import random
from logger import log_event
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from circleshape import CircleShape


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            randomankle = random.uniform(20, 50)
            new_vector_asteroid1 = self.velocity.rotate(randomankle)
            new_vector_asteroid2 = self.velocity.rotate(-randomankle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            splitted_asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
            splitted_asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
            splitted_asteroid1.velocity = new_vector_asteroid1 * 1.2
            splitted_asteroid2.velocity = new_vector_asteroid2 * 1.2
