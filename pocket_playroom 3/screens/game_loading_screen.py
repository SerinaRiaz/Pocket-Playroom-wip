import pygame
from screens.base_screen import Screen, make_button, draw_button
import config


class GameLoadingScreen(Screen):
    """Shown right before a game starts. Reused for every game - it reads
    app.state_data["selected_game"] to know which one's high score to show
    and which game screen to launch when Start is tapped."""

    def __init__(self, app):
        super().__init__(app)
        self.title_font = pygame.font.Font(config.FONT_NAME, 30)
        self.score_font = pygame.font.Font(config.FONT_NAME, 18)
        self.button_font = pygame.font.Font(config.FONT_NAME, 22)

        button_w, button_h = 160, 56
        self.start_button = make_button(
            pygame.Rect(
                (config.SCREEN_WIDTH - button_w) // 2,
                config.SCREEN_HEIGHT - 90,
                button_w,
                button_h,
            ),
            "Start",
            self.button_font,
            config.COLOR_PRIMARY,
            config.COLOR_WHITE,
        )

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.start_button["rect"].collidepoint(event.pos):
                game = self.app.state_data["selected_game"]
                # Each game id maps to its own screen name registered in main.py.
                # "runner" -> "runner_game", etc. Add more as you build them.
                self.app.go_to(f"{game['id']}_game")

    def draw(self, surface):
        surface.fill(config.COLOR_BG_ALT)

        game = self.app.state_data.get("selected_game", {"name": "Game"})
        character = self.app.state_data.get("selected_character")

        title_surf = self.title_font.render(game["name"], True, config.COLOR_TEXT)
        title_rect = title_surf.get_rect(
            center=(config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT // 2 - 60)
        )
        surface.blit(title_surf, title_rect)

        high_score = self.app.high_scores.get(game["id"])
        score_surf = self.score_font.render(
            f"High Score: {high_score}", True, config.COLOR_ACCENT
        )
        score_rect = score_surf.get_rect(
            center=(config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT // 2 - 20)
        )
        surface.blit(score_surf, score_rect)

        if character:
            char_surf = self.score_font.render(
                f"Playing as: {character['name']}", True, config.COLOR_TEXT
            )
            char_rect = char_surf.get_rect(
                center=(config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT // 2 + 10)
            )
            surface.blit(char_surf, char_rect)

        draw_button(surface, self.start_button)
