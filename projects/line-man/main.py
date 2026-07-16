#!/usr/bin/env python3

import pygame
import math

WINDOW_SIZE = (640, 480)

class Player():
    pos: pygame.Vector2
    angle: float # 0 to 360
    velocity = 5

    def __init__(self, pos: pygame.Vector2, angle = 0):
        self.pos = pos
        self.angle = angle

    def draw(self, surface: pygame.Surface):
        radius = 10
        line_len = 20
        color = "red"

        delta_y = line_len * math.sin(self.angle)
        delta_x = line_len * math.cos(self.angle)
        line_start = self.pos
        line_end = (self.pos.x + delta_x, self.pos.y + delta_y)

        pygame.draw.circle(surface, color, self.pos, radius);
        pygame.draw.line(surface, color, line_start, line_end)

    def move(self):
        delta_y = self.velocity * math.sin(self.angle)
        delta_x = self.velocity * math.cos(self.angle)
        self.pos.x += delta_x
        self.pos.y += delta_y


def main():
    pygame.init()
    window = pygame.display.set_mode(WINDOW_SIZE)
    clock = pygame.time.Clock()

    player = Player(pygame.Vector2(320, 240))

    running = True
    while running:
        # Handle input
        for event in pygame.event.get():
            print(event)
            if event.type == pygame.QUIT:
                running = False
                break;
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                    break;

        keys = pygame.key.get_pressed()
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            player.angle -= 0.1
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            player.angle += 0.1
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            player.move()

        # Draw
        window.fill("black")
        player.draw(window)
        pygame.display.update()

        # Set the framerate
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()
