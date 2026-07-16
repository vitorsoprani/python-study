#!../../venv/bin/python3
import pygame

WINDOW_SIZE = (640, 480)

def main():
    pygame.init()
    # Initialize the window and saves a reference to the display surface
    window = pygame.display.set_mode(WINDOW_SIZE)
    window.fill("black")

    running = True
    while running:

        # Processing input
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_F11:
                pygame.display.toggle_fullscreen()

            print(event)

        # Rendering
        window.set_at((320, 240), "white")
        pygame.draw.line(window, "purple", (0, 0), (640, 400), 3)
        pygame.display.update()

    pygame.quit()

if __name__ == "__main__":
    main()
