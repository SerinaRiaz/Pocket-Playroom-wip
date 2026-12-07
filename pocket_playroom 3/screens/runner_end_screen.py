import os
import pygame
from screens.base_screen import Screen
import config

ASSETS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets")


class RunnerEndScreen(Screen):
    """Shown right after a run ends: plaid background, small logo,
    "High Score" heading, the best score for this game, and a home
    button (bottom-right) back to the game select screen."""

    def __init__(self, app):
        super().__init__(app)

        self.bg = pygame.image.load(os.path.join(ASSETS_DIR, "plaid_bg.png")).convert()

        logo_raw = pygame.image.load(os.path.join(ASSETS_DIR, "logo.png")).convert_alpha()
        logo_w = 150
        logo_h = int(logo_raw.get_height() * (logo_w / logo_raw.get_width()))
        self.logo = pygame.transform.smoothscale(logo_raw, (logo_w, logo_h))
        self.logo_rect = self.logo.get_rect(topleft=(16, 12))

        home_raw = pygame.image.load(os.path.join(ASSETS_DIR, "home_icon.png")).convert_alpha()
        home_size = 48
        self.home_icon = pygame.transform.smoothscale(home_raw, (home_size, home_size))
        self.home_rect = self.home_icon.get_rect(
            bottomright=(config.SCREEN_WIDTH - 16, config.SCREEN_HEIGHT - 14)
        )

        self.heading_font = pygame.font.Font(config.FONT_NAME, 26)
        self.score_font = pygame.font.Font(config.FONT_NAME, 34)
        self.score_font.set_bold(True)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.home_rect.collidepoint(event.pos):
                self.app.go_to("game_select")

    def draw(self, surface):
        surface.blit(self.bg, (0, 0))
        surface.blit(self.logo, self.logo_rect)

        game = self.app.state_data.get("selected_game", {"id": "runner"})
        high_score = self.app.high_scores.get(game["id"])
        last_score = self.app.state_data.get("last_score", high_score)

        heading_center = (config.SCREEN_WIDTH // 2, 140)
        shadow = self.heading_font.render("High Score", True, (140, 70, 105))
        shadow_rect = shadow.get_rect(center=(heading_center[0] + 2, heading_center[1] + 2))
        surface.blit(shadow, shadow_rect)
        heading = self.heading_font.render("High Score", True, config.COLOR_WHITE)
        heading_rect = heading.get_rect(center=heading_center)
        surface.blit(heading, heading_rect)

        score_center = (config.SCREEN_WIDTH // 2, 190)
        score_shadow = self.score_font.render(f"{high_score}s", True, (200, 160, 230))
        score_shadow_rect = score_shadow.get_rect(
            center=(score_center[0] + 2, score_center[1] + 2)
        )
        surface.blit(score_shadow, score_shadow_rect)
        score_surf = self.score_font.render(f"{high_score}s", True, (160, 130, 220))
        score_rect = score_surf.get_rect(center=score_center)
        surface.blit(score_surf, score_rect)

        if last_score != high_score:
            last_surf = pygame.font.Font(config.FONT_NAME, 16).render(
                f"this run: {last_score}s", True, config.COLOR_TEXT
            )
            last_rect = last_surf.get_rect(center=(config.SCREEN_WIDTH // 2, 230))
            surface.blit(last_surf, last_rect)

        surface.blit(self.home_icon, self.home_rect)
