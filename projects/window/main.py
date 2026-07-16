import pygame

WINDOW_SIZE = (640, 480)

def main():
    pygame.init()
    # Initialize the window and saves a reference to the display surface
    display_sur = pygame.display.set_mode(WINDOW_SIZE)
    pygame.display.toggle_fullscreen()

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
        display_sur.fill("#0e6c9c")
        pygame.display.update()

    pygame.quit()

if __name__ == "__main__":
    main()
