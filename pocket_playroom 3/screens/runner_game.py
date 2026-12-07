import os
import random
import pygame
from screens.base_screen import Screen
import config

ASSETS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets")

# --- Tweakable gameplay feel ---
GRAVITY = 1500.0          # px/s^2, how fast the player falls
JUMP_VELOCITY = -430.0    # px/s, upward speed from a standard jump
DOUBLE_JUMP_VELOCITY = -500.0  # px/s, upward speed applied again on the 2nd jump
GROUND_Y = config.SCREEN_HEIGHT - 50   # where the player's feet rest
PLAYER_X = 90             # player stays at a fixed x, world scrolls past them

OBSTACLE_SPEED_START = 220.0   # px/s
OBSTACLE_SPEED_MAX = 420.0
SPEED_RAMP_PER_SEC = 4.0        # how quickly obstacles speed up over time

SPAWN_GAP_MIN = 0.9   # seconds between obstacles, at minimum
SPAWN_GAP_MAX = 1.6


class RunnerGame(Screen):
    def __init__(self, app):
        super().__init__(app)

        bg_raw = pygame.image.load(os.path.join(ASSETS_DIR, "bg_loop.jpg")).convert()
        scale = config.SCREEN_HEIGHT / bg_raw.get_height()
        bg_w = int(bg_raw.get_width() * scale)
        self.bg = pygame.transform.smoothscale(bg_raw, (bg_w, config.SCREEN_HEIGHT))
        self.bg_w = bg_w

        self.obstacle_sprites = {
            "one_jump": self._load_obstacle("obstacle_one_jump.png", height=26),
            "double_jump": self._load_obstacle("obstacle_double_jump.png", height=58),
        }

        self.score_font = pygame.font.Font(config.FONT_NAME, 22)

        self.player_sprite = None  # set in on_enter(), depends on chosen character

    def _load_obstacle(self, filename, height):
        raw = pygame.image.load(os.path.join(ASSETS_DIR, filename)).convert_alpha()
        scale = height / raw.get_height()
        width = int(raw.get_width() * scale)
        return pygame.transform.scale(raw, (width, height))

    def _load_player_sprite(self):
        character = self.app.state_data.get("selected_character")
        filename = character["image"] if character else "char_apple.png"
        raw = pygame.image.load(os.path.join(ASSETS_DIR, filename)).convert_alpha()
        target_h = 60
        scale = target_h / raw.get_height()
        target_w = int(raw.get_width() * scale)
        return pygame.transform.scale(raw, (target_w, target_h))

    def on_enter(self):
        """Called every time we arrive at this screen (see App.go_to) so a
        fresh run always starts from a clean state."""
        self.player_sprite = self._load_player_sprite()
        self.player_y = float(GROUND_Y - self.player_sprite.get_height())
        self.player_vel_y = 0.0
        self.jumps_used = 0
        self.on_ground = True

        self.bg_scroll_x = 0.0
        self.obstacles = []  # list of dicts: {"type", "x", "sprite"}
        self.time_since_spawn = 0.0
        self.next_spawn_gap = random.uniform(SPAWN_GAP_MIN, SPAWN_GAP_MAX)
        self.obstacle_speed = OBSTACLE_SPEED_START
        self.elapsed = 0.0
        self.game_over = False

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            self._try_jump()

    def _try_jump(self):
        if self.jumps_used == 0:
            self.player_vel_y = JUMP_VELOCITY
            self.jumps_used = 1
            self.on_ground = False
        elif self.jumps_used == 1:
            self.player_vel_y = DOUBLE_JUMP_VELOCITY
            self.jumps_used = 2

    def update(self, dt):
        if self.game_over:
            return

        self.elapsed += dt

        # --- scroll background ---
        self.bg_scroll_x -= self.obstacle_speed * dt
        if self.bg_scroll_x <= -self.bg_w:
            self.bg_scroll_x += self.bg_w

        # --- speed ramps up the longer you survive ---
        self.obstacle_speed = min(
            OBSTACLE_SPEED_MAX, OBSTACLE_SPEED_START + self.elapsed * SPEED_RAMP_PER_SEC
        )

        # --- player physics ---
        self.player_vel_y += GRAVITY * dt
        self.player_y += self.player_vel_y * dt
        ground_level = GROUND_Y - self.player_sprite.get_height()
        if self.player_y >= ground_level:
            self.player_y = ground_level
            self.player_vel_y = 0.0
            self.jumps_used = 0
            self.on_ground = True

        # --- spawn obstacles ---
        self.time_since_spawn += dt
        if self.time_since_spawn >= self.next_spawn_gap:
            self.time_since_spawn = 0.0
            self.next_spawn_gap = random.uniform(SPAWN_GAP_MIN, SPAWN_GAP_MAX)
            obstacle_type = random.choice(["one_jump", "double_jump"])
            self.obstacles.append(
                {"type": obstacle_type, "x": float(config.SCREEN_WIDTH + 10)}
            )

        # --- move obstacles + check collisions ---
        player_rect = pygame.Rect(
            PLAYER_X + 10,
            int(self.player_y) + 8,
            self.player_sprite.get_width() - 20,
            self.player_sprite.get_height() - 12,
        )

        still_onscreen = []
        for obstacle in self.obstacles:
            obstacle["x"] -= self.obstacle_speed * dt
            sprite = self.obstacle_sprites[obstacle["type"]]
            if obstacle["x"] > -sprite.get_width():
                still_onscreen.append(obstacle)

            obstacle_rect = pygame.Rect(
                int(obstacle["x"]) + 4,
                GROUND_Y - sprite.get_height() + 4,
                sprite.get_width() - 8,
                sprite.get_height() - 6,
            )
            if player_rect.colliderect(obstacle_rect):
                self._end_game()
                return
        self.obstacles = still_onscreen

    def _end_game(self):
        self.game_over = True
        game = self.app.state_data.get("selected_game", {"id": "runner"})
        final_score = int(self.elapsed)
        self.app.state_data["last_score"] = final_score
        self.app.high_scores.submit(game["id"], final_score)
        self.app.go_to("runner_end")

    def draw(self, surface):
        # two copies of the background side by side so it loops seamlessly
        x = int(self.bg_scroll_x)
        surface.blit(self.bg, (x, 0))
        surface.blit(self.bg, (x + self.bg_w, 0))

        for obstacle in self.obstacles:
            sprite = self.obstacle_sprites[obstacle["type"]]
            surface.blit(sprite, (int(obstacle["x"]), GROUND_Y - sprite.get_height()))

        surface.blit(self.player_sprite, (PLAYER_X, int(self.player_y)))

        score_surf = self.score_font.render(f"{int(self.elapsed)}s", True, config.COLOR_WHITE)
        surface.blit(score_surf, (16, 12))
