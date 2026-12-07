import os
import pygame
from screens.base_screen import Screen
import config

ASSETS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets")


class GameSelectScreen(Screen):
    """Plaid background, small logo top-left, "GAMES" heading, and a tappable
    list of games pulled straight from config.GAMES."""

    def __init__(self, app):
        super().__init__(app)

        self.bg = pygame.image.load(os.path.join(ASSETS_DIR, "plaid_bg.png")).convert()

        logo_raw = pygame.image.load(os.path.join(ASSETS_DIR, "logo.png")).convert_alpha()
        logo_w = 150
        logo_h = int(logo_raw.get_height() * (logo_w / logo_raw.get_width()))
        self.logo = pygame.transform.smoothscale(logo_raw, (logo_w, logo_h))
        self.logo_rect = self.logo.get_rect(topleft=(16, 12))

        self.heading_font = pygame.font.Font(config.FONT_NAME, 28)
        self.heading_font.set_bold(True)
        self.item_font = pygame.font.Font(config.FONT_NAME, 22)
        self.item_font.set_bold(True)

        self.items = []  # list of (pygame.Rect, game_dict) for tap detection
        start_y = self.logo_rect.bottom + 30
        row_h = 40
        for i, game in enumerate(config.GAMES):
            rect = pygame.Rect(30, start_y + i * row_h, config.SCREEN_WIDTH - 60, row_h - 8)
            self.items.append((rect, game))

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            for rect, game in self.items:
                if rect.collidepoint(event.pos):
                    self.app.state_data["selected_game"] = game
                    self.app.go_to("character_select")

    def draw(self, surface):
        surface.blit(self.bg, (0, 0))
        surface.blit(self.logo, self.logo_rect)

        heading_center = (
            config.SCREEN_WIDTH // 2,
            self.logo_rect.top + self.logo_rect.height // 2,
        )
        # soft dark shadow behind white text so it pops against the busy plaid
        shadow_surf = self.heading_font.render("GAMES", True, (140, 70, 105))
        shadow_rect = shadow_surf.get_rect(center=(heading_center[0] + 2, heading_center[1] + 2))
        surface.blit(shadow_surf, shadow_rect)
        heading_surf = self.heading_font.render("GAMES", True, (255, 255, 255))
        heading_rect = heading_surf.get_rect(center=heading_center)
        surface.blit(heading_surf, heading_rect)

        for rect, game in self.items:
            # rounded pill behind each row so the label reads clearly over the plaid
            pygame.draw.rect(surface, (255, 255, 255), rect, border_radius=14)
            pygame.draw.rect(surface, config.COLOR_PRIMARY, rect, width=2, border_radius=14)
            label_surf = self.item_font.render(game["name"], True, config.COLOR_PRIMARY_DARK)
            label_rect = label_surf.get_rect(midleft=(rect.left + 14, rect.centery))
            surface.blit(label_surf, label_rect)
