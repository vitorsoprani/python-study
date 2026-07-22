#!/usr/bin/env python3

import pygame
from player import Player

WINDOW_SIZE = (640, 480)

def main():
    pygame.init()
    display = pygame.display.set_mode(WINDOW_SIZE)
    clock = pygame.time.Clock()

    player = Player(pygame.Vector2(320, 240))
    movement: pygame.Vector2

    running = True
    while running:
        # Handling input:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

        movement = pygame.Vector2(0, 0)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            movement += pygame.Vector2(0, 1)
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            movement += pygame.Vector2(-1, 0)
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            movement += pygame.Vector2(0, -1)
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            movement += pygame.Vector2(1, 0)

        # Updating:
        print(movement)
        player.update_dir(int(movement.x))
        player.update_vel(int(movement.y))
        player.update_pos()

        # Rendering:
        display.fill("black")
        player.draw(display)
        pygame.display.update()

        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()

