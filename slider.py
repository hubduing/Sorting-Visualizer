import pygame


class Slider:
    def __init__(self, x, y, width, min_val, max_val, initial_val, label="", font=None):
        self.rect = pygame.Rect(x, y, width, 28)
        self.min_val = min_val
        self.max_val = max_val
        self.value = initial_val
        self.label = label
        self.font = font or pygame.font.Font(None, 22)
        self.dragging = False
        self.handle_radius = 9
        self.track_rect = pygame.Rect(0, 0, 40, 5)

    def get_value(self):
        return self.value

    def _pos_to_value(self, pos_x):
        if self.track_rect.width == 0:
            return self.min_val
        rel = (pos_x - self.track_rect.left) / self.track_rect.width
        ratio = max(0.0, min(1.0, rel))
        return int(self.min_val + ratio * (self.max_val - self.min_val))

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.track_rect.collidepoint(event.pos) or \
               self.rect.collidepoint(event.pos):
                self.dragging = True
                self.value = self._pos_to_value(event.pos[0])
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self.dragging = False
        elif event.type == pygame.MOUSEMOTION and self.dragging:
            self.value = self._pos_to_value(event.pos[0])

    def draw(self, screen):
        label_surf = self.font.render(self.label, True, (155, 160, 170))
        val_surf = self.font.render(str(self.value), True, (220, 225, 235))

        gap = 10
        lw = label_surf.get_width()
        vw = val_surf.get_width()
        track_w = self.rect.width - lw - vw - gap * 3
        track_x = self.rect.x + lw + gap
        track_y = self.rect.centery - 2
        self.track_rect = pygame.Rect(track_x, track_y, max(40, track_w), 5)

        screen.blit(label_surf, (self.rect.x, self.rect.centery - label_surf.get_height() // 2))
        val_rect = val_surf.get_rect(right=self.rect.right, centery=self.rect.centery)
        screen.blit(val_surf, val_rect)

        pygame.draw.rect(screen, (55, 57, 64), self.track_rect, border_radius=3)

        fill_w = int(self.track_rect.width * (self.value - self.min_val) / (self.max_val - self.min_val))
        if fill_w > 0:
            fill_rect = pygame.Rect(self.track_rect.x, self.track_rect.y, fill_w, self.track_rect.height)
            pygame.draw.rect(screen, (100, 145, 230), fill_rect, border_radius=3)

        hx = self.track_rect.x + fill_w
        hy = self.track_rect.centery
        pygame.draw.circle(screen, (180, 200, 230), (hx, hy), self.handle_radius)
