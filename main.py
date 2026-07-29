import pygame
from sortarray import Array
from visualizer import Visualizer
from panel import Panel, PANEL_HEIGHT

WIDTH, HEIGHT = 1400, 900
FPS = 60


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Sorting Visualizer")
    clock = pygame.time.Clock()

    array = Array(size=50, min_value=10, max_value=400)
    visualizer = Visualizer(screen, array, PANEL_HEIGHT + 5)
    panel = Panel(screen, array)

    running = True
    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            panel.handle_event(event)

        panel.update()

        visualizer.highlight_i = panel.highlight_i
        visualizer.highlight_j = panel.highlight_j
        visualizer.highlight_swapped = panel.highlight_swapped
        visualizer.highlight_sorted_until = panel.highlight_sorted_until

        screen.fill((14, 14, 18))
        visualizer.draw()
        panel.draw()
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
