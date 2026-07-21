#!/usr/bin/env python3

import pygame

WINDOW_SIZE = (640, 480)

class Player():
    def __init__(self, pos: pygame.Vector2):
        self.pos = pos
        self.direction = pygame.Vector2(1, 0)
        self.linear_v = 5
        self.angular_v = 0.1

    def draw(self, surface: pygame.Surface):
        radius = 10
        line_len = 20
        color = "red"

        line_start = self.pos
        line_end = self.pos + (self.direction * line_len)

        pygame.draw.circle(surface, color, self.pos, radius);
        pygame.draw.line(surface, color, line_start, line_end)

    def move(self, direction_sign: int):
        self.pos += (self.direction * self.linear_v * direction_sign)

    def rotate(self, rotation_sign: int):
        self.direction.rotate_rad_ip(self.angular_v * rotation_sign)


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
            player.rotate(-1)
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            player.rotate(1)
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            player.move(1)
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            player.move(-1)

        # Draw
        window.fill("black")
        player.draw(window)
        pygame.display.update()

        # Set the framerate
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()
