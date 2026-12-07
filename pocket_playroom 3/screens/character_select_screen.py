import os
import pygame
from screens.base_screen import Screen
import config

ASSETS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets")


class CharacterSelectScreen(Screen):
    """Shows each character from config.CHARACTERS as a tappable sprite
    on a white circle badge, pixel-art scaled so it stays crisp."""

    def __init__(self, app):
        super().__init__(app)
        self.title_font = pygame.font.Font(config.FONT_NAME, 24)
        self.name_font = pygame.font.Font(config.FONT_NAME, 16)

        self.bg = pygame.image.load(os.path.join(ASSETS_DIR, "plaid_bg.png")).convert()

        radius = 44
        gap = 30
        total_w = len(config.CHARACTERS) * (radius * 2) + (len(config.CHARACTERS) - 1) * gap
        start_x = (config.SCREEN_WIDTH - total_w) // 2 + radius
        y = config.SCREEN_HEIGHT // 2 + 10

        self.circles = []  # list of (center_pos, radius, character_dict, scaled_sprite)
        for i, character in enumerate(config.CHARACTERS):
            x = start_x + i * (radius * 2 + gap)
            sprite_raw = pygame.image.load(
                os.path.join(ASSETS_DIR, character["image"])
            ).convert_alpha()
            # scale pixel art up with nearest-neighbour (pygame.transform.scale)
            # so it stays crisp instead of blurry
            target_h = int(radius * 1.5)
            scale = target_h / sprite_raw.get_height()
            target_w = int(sprite_raw.get_width() * scale)
            sprite = pygame.transform.scale(sprite_raw, (target_w, target_h))
            self.circles.append(((x, y), radius, character, sprite))

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            for center, radius, character, sprite in self.circles:
                dx = event.pos[0] - center[0]
                dy = event.pos[1] - center[1]
                if dx * dx + dy * dy <= radius * radius:
                    self.app.state_data["selected_character"] = character
                    self.app.go_to("game_loading")

    def draw(self, surface):
        surface.blit(self.bg, (0, 0))

        title_surf = self.title_font.render("Pick your character", True, config.COLOR_TEXT)
        title_rect = title_surf.get_rect(center=(config.SCREEN_WIDTH // 2, 50))
        surface.blit(title_surf, title_rect)

        for center, radius, character, sprite in self.circles:
            pygame.draw.circle(surface, (255, 255, 255), center, radius)
            pygame.draw.circle(surface, config.COLOR_PRIMARY, center, radius, width=3)
            sprite_rect = sprite.get_rect(center=center)
            surface.blit(sprite, sprite_rect)

            name_surf = self.name_font.render(character["name"], True, config.COLOR_TEXT)
            name_rect = name_surf.get_rect(center=(center[0], center[1] + radius + 18))
            surface.blit(name_surf, name_rect)
