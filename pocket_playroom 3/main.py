"""
Pocket Playroom - main entry point

Run on your laptop:
    python3 main.py

Run on the Pi (fullscreen, drawing to the 3.5" screen's framebuffer):
    RUNNING_ON_PI=1 python3 main.py
"""
try:
    import pygame
except ImportError:
    print("Pygame is not installed. Please install it by running 'pip install pygame'.")
    sys.exit(1)
import sys

import config
from highscore_manager import HighScoreManager
from screens.loading_screen import LoadingScreen
from screens.game_select_screen import GameSelectScreen
from screens.character_select_screen import CharacterSelectScreen
from screens.game_loading_screen import GameLoadingScreen
from screens.runner_game import RunnerGame
from screens.runner_end_screen import RunnerEndScreen


class App:
    def __init__(self):
        pygame.init()

        if config.RUNNING_ON_PI:
            # Draw straight to the framebuffer, fullscreen, no window chrome.
            self.surface = pygame.display.set_mode(
                (config.SCREEN_WIDTH, config.SCREEN_HEIGHT), pygame.FULLSCREEN
            )
            pygame.mouse.set_visible(False)  # no cursor needed on a touchscreen
        else:
            # Normal window for developing on your laptop.
            self.surface = pygame.display.set_mode(
                (config.SCREEN_WIDTH, config.SCREEN_HEIGHT)
            )
            pygame.display.set_caption("Pocket Playroom")

        self.clock = pygame.time.Clock()
        self.high_scores = HighScoreManager()

        # Shared data that screens read/write as the player moves through
        # the flow, e.g. which game and character were picked.
        self.state_data = {}

        # Every screen in the app, keyed by the name used in go_to().
        # Add new games here as you build them, e.g. "flappy_game": FlappyGame(self)
        self.screens = {
            "loading": LoadingScreen(self),
            "game_select": GameSelectScreen(self),
            "character_select": CharacterSelectScreen(self),
            "game_loading": GameLoadingScreen(self),
            "runner_game": RunnerGame(self),
            "runner_end": RunnerEndScreen(self),
        }
        self.current_screen = self.screens["loading"]

    def go_to(self, screen_name):
        if screen_name not in self.screens:
            print(f"[Pocket Playroom] No screen registered for '{screen_name}' yet.")
            return
        self.current_screen = self.screens[screen_name]
        self.current_screen.on_enter()

    def run(self):
        running = True
        while running:
            dt = self.clock.tick(config.FPS) / 1000.0  # seconds since last frame

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    running = False  # handy for quitting the windowed dev version
                else:
                    self.current_screen.handle_event(event)

            self.current_screen.update(dt)
            self.current_screen.draw(self.surface)
            pygame.display.flip()

        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    App().run()
