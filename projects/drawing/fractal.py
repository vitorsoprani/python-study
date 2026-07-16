#!/usr/bin/env python3
import pygame
import math
import random

WINDOW_SIZE = (640, 480)
L = 554.256258422
H = L * math.sqrt(3.0/4.0)

class Fractal():
    def __init__(self, p1:pygame.Vector2, p2:pygame.Vector2, p3:pygame.Vector2):
        self.vertices = (p1, p2, p3)
        self.v = pygame.Vector2(p1)

    def draw(self, surface:pygame.Surface, color = "white"):
        for vertex in self.vertices:
            surface.set_at((int(vertex.x), int(vertex.y)), color)

        surface.set_at((int(self.v.x), int(self.v.y)), color)

    def update_v(self):
        # Choose a random vertex
        target = random.choice(self.vertices)
        # Set v to the middle point btween v and p
        self.v = self.v.lerp(target, 0.5)

def main():
    pygame.init()
    # Initialize the window and saves a reference to the display surface
    window = pygame.display.set_mode(WINDOW_SIZE)
    window.fill("black")

    clock = pygame.time.Clock()

    p1 = pygame.Vector2(320, 0)
    p2 = pygame.Vector2(320 - L/2, H)
    p3 = pygame.Vector2(320 + L/2, H)

    frac = Fractal(p1, p2, p3)

    running = True
    while running:
        # Processing input
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        frac.update_v()
        frac.draw(window)
        pygame.display.update()

        clock.tick(220)

    pygame.quit()

if __name__ == "__main__":
    main()
