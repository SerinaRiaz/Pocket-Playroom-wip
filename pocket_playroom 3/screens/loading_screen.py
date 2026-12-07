import os
import pygame
from screens.base_screen import Screen
import config

ASSETS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets")


class LoadingScreen(Screen):
    """First screen: your plaid + cat background, the Pocket Playroom logo,
    and your hand-drawn Start button."""

    def __init__(self, app):
        super().__init__(app)

        self.bg = pygame.image.load(os.path.join(ASSETS_DIR, "loading_bg.png")).convert()

        logo_raw = pygame.image.load(os.path.join(ASSETS_DIR, "logo.png")).convert_alpha()
        logo_w = 320
        logo_h = int(logo_raw.get_height() * (logo_w / logo_raw.get_width()))
        self.logo = pygame.transform.smoothscale(logo_raw, (logo_w, logo_h))
        self.logo_rect = self.logo.get_rect(center=(config.SCREEN_WIDTH // 2, 40))

        btn_raw = pygame.image.load(os.path.join(ASSETS_DIR, "start_button.png")).convert_alpha()
        btn_w = 130
        btn_h = int(btn_raw.get_height() * (btn_w / btn_raw.get_width()))
        self.start_button_img = pygame.transform.smoothscale(btn_raw, (btn_w, btn_h))
        self.start_button_rect = self.start_button_img.get_rect(
            center=(config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT - 55)
        )

        self.credit_font = pygame.font.Font(config.FONT_NAME, 12)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.start_button_rect.collidepoint(event.pos):
                self.app.go_to("game_select")

    def draw(self, surface):
        surface.blit(self.bg, (0, 0))
        surface.blit(self.logo, self.logo_rect)
        surface.blit(self.start_button_img, self.start_button_rect)

        credit_surf = self.credit_font.render(
            "Made with love by SerinaRiaz \u2728", True, (255, 255, 255)
        )
        credit_rect = credit_surf.get_rect(
            center=(config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT - 12)
        )
        surface.blit(credit_surf, credit_rect)
