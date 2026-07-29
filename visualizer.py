import pygame
from sortarray import Array

WHITE = (220, 225, 235)
YELLOW = (250, 230, 60)
RED = (230, 60, 60)
GREEN = (60, 200, 80)


class Visualizer:
    BG_COLOR = (14, 14, 18)

    def __init__(self, screen: pygame.Surface, array: Array, top_margin: int = 0):
        self.screen = screen
        self.array = array
        self.x_offset = 30
        self.top_margin = top_margin
        self.bottom_margin = 20
        self.highlight_i = -1
        self.highlight_j = -1
        self.highlight_swapped = False
        self.highlight_sorted_until = -1

    def draw(self):
        if not self.array.data:
            return

        screen_width, screen_height = self.screen.get_size()
        draw_width = screen_width - self.x_offset * 2
        bar_width = draw_width / len(self.array)
        max_val = max(self.array.data) or 1
        available_height = screen_height - self.top_margin - self.bottom_margin

        for idx, value in enumerate(self.array.data):
            bar_height = (value / max_val) * available_height

            if idx == self.highlight_i or idx == self.highlight_j:
                if self.highlight_swapped:
                    color = RED
                else:
                    color = YELLOW
            elif self.highlight_sorted_until >= 0 and idx >= self.highlight_sorted_until:
                color = GREEN
            else:
                color = WHITE

            x = self.x_offset + idx * bar_width
            y = self.top_margin + available_height - bar_height
            rect = pygame.Rect(x, y, max(1, bar_width - 1), max(1, bar_height))
            pygame.draw.rect(self.screen, color, rect)
