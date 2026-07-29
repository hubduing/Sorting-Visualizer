import pygame
from button import Button
from slider import Slider
from algorithms.bubble_sort import BubbleSort

PANEL_HEIGHT = 130
BTN_W = 110
BTN_H = 38
BTN_GAP = 12
ALGO_NAME = "Bubble Sort"


class Panel:
    BG_COLOR = (22, 24, 28)
    SEPARATOR_COLOR = (40, 42, 50)
    TITLE_COLOR = (220, 225, 235)
    STATS_COLOR = (155, 160, 170)
    ALGO_COLOR = (160, 170, 185)

    def __init__(self, screen: pygame.Surface, array):
        self.screen = screen
        self.array = array
        self.screen_w, self.screen_h = screen.get_size()
        self.rect = pygame.Rect(0, 0, self.screen_w, PANEL_HEIGHT)

        self.sort_steps = []
        self.sort_index = 0
        self.sorting = False
        self.paused = False
        self.last_step_time = 0
        self.comparisons = 0
        self.swaps = 0
        self.start_time = 0

        self.highlight_i = -1
        self.highlight_j = -1
        self.highlight_swapped = False
        self.highlight_sorted_until = -1

        total_w = BTN_W * 4 + BTN_GAP * 3
        bx = (self.screen_w - total_w) // 2
        by = 52

        self.generate_btn = Button(bx, by, BTN_W, BTN_H, "Generate")
        self.start_btn = Button(bx + (BTN_W + BTN_GAP), by, BTN_W, BTN_H, "Start")
        self.pause_btn = Button(bx + (BTN_W + BTN_GAP) * 2, by, BTN_W, BTN_H, "Pause")
        self.stop_btn = Button(bx + (BTN_W + BTN_GAP) * 3, by, BTN_W, BTN_H, "Stop")

        sw = 200
        sx = self.screen_w - sw - 30
        sy = 96
        self.speed_slider = Slider(sx, sy, sw, 1, 200, 100, "Speed")

        self.title_font = pygame.font.Font(None, 30)
        self.stats_font = pygame.font.Font(None, 22)
        self.algo_font = pygame.font.Font(None, 22)

    def draw(self):
        pygame.draw.rect(self.screen, self.BG_COLOR, self.rect)
        pygame.draw.line(self.screen, self.SEPARATOR_COLOR,
                         (0, PANEL_HEIGHT), (self.screen_w, PANEL_HEIGHT), 1)

        title_surf = self.title_font.render("Sorting Visualizer", True, self.TITLE_COLOR)
        title_rect = title_surf.get_rect(topleft=(24, 14))
        self.screen.blit(title_surf, title_rect)

        elapsed = 0
        if self.start_time > 0:
            if self.sorting:
                elapsed = (pygame.time.get_ticks() - self.start_time) / 1000
            else:
                elapsed = self.elapsed_time if hasattr(self, 'elapsed_time') else 0

        stats_text = f"Compares: {self.comparisons}    Swaps: {self.swaps}    Time: {elapsed:.2f}s"
        stats_surf = self.stats_font.render(stats_text, True, self.STATS_COLOR)
        stats_rect = stats_surf.get_rect(right=self.screen_w - 24, centery=title_rect.centery)
        self.screen.blit(stats_surf, stats_rect)

        algo_surf = self.algo_font.render(f"Algorithm: {ALGO_NAME}", True, self.ALGO_COLOR)
        self.screen.blit(algo_surf, (24, 100))

        self.generate_btn.draw(self.screen)
        self.start_btn.draw(self.screen)
        self.pause_btn.draw(self.screen)
        self.stop_btn.draw(self.screen)
        self.speed_slider.draw(self.screen)

    def update(self):
        if not self.sorting or self.paused:
            return
        now = pygame.time.get_ticks()
        delay = max(1, 201 - self.speed_slider.get_value())
        if now - self.last_step_time >= delay:
            if self.sort_index < len(self.sort_steps):
                step = self.sort_steps[self.sort_index]
                data, i, j, swapped, sorted_until = step
                if self.sort_index > 0:
                    self.comparisons += 1
                    if swapped:
                        self.swaps += 1
                self.array.data[:] = data
                self.highlight_i = i
                self.highlight_j = j
                self.highlight_swapped = swapped
                self.highlight_sorted_until = sorted_until
                self.sort_index += 1
                self.last_step_time = now
            else:
                self.sorting = False
                self.elapsed_time = (pygame.time.get_ticks() - self.start_time) / 1000
                self.pause_btn.text = "Pause"
                self.highlight_i = -1
                self.highlight_j = -1
                self.highlight_swapped = False
                self.highlight_sorted_until = 0

    def handle_event(self, event):
        if self.generate_btn.handle_event(event):
            self.sorting = False
            self.paused = False
            self.pause_btn.text = "Pause"
            self.comparisons = 0
            self.swaps = 0
            self.start_time = 0
            self.highlight_i = -1
            self.highlight_j = -1
            self.highlight_swapped = False
            self.highlight_sorted_until = -1
            self.array.regenerate()
        elif self.start_btn.handle_event(event):
            sorter = BubbleSort()
            steps = sorter.sort(self.array.data)
            first = (self.array.data[:], -1, -1, False, len(self.array.data))
            self.sort_steps = [first] + steps
            self.sort_index = 0
            self.sorting = True
            self.paused = False
            self.pause_btn.text = "Pause"
            self.last_step_time = pygame.time.get_ticks()
            self.start_time = pygame.time.get_ticks()
            self.elapsed_time = 0
            self.comparisons = 0
            self.swaps = 0
        elif self.pause_btn.handle_event(event):
            if self.sorting:
                if not self.paused:
                    self.paused = True
                    self.pause_btn.text = "Resume"
                else:
                    self.paused = False
                    self.pause_btn.text = "Pause"
                    self.last_step_time = pygame.time.get_ticks()
        elif self.stop_btn.handle_event(event):
            self.sorting = False
            self.paused = False
            self.pause_btn.text = "Pause"
            self.highlight_i = -1
            self.highlight_j = -1
            self.highlight_swapped = False
            self.highlight_sorted_until = -1
            if self.start_time > 0:
                self.elapsed_time = (pygame.time.get_ticks() - self.start_time) / 1000
        self.speed_slider.handle_event(event)
