"""
Every screen (loading screen, game select, character select, etc.)
inherits from this. Keeps main.py's loop dead simple: it just calls
handle_event / update / draw on whichever screen is currently active.
"""


class Screen:
    def __init__(self, app):
        self.app = app  # reference back to the main App, so screens can
        # switch to other screens or read shared state (like which
        # character/game was picked)

    def on_enter(self):
        """Called by App.go_to() every time this screen becomes active.
        Override this to reset state so a screen (like a game) always
        starts fresh instead of continuing from where it left off."""
        pass

    def handle_event(self, event):
        """Called once per Pygame event (taps show up as MOUSEBUTTONDOWN)."""
        pass

    def update(self, dt):
        """Called once per frame. dt = seconds since last frame."""
        pass

    def draw(self, surface):
        """Called once per frame, after update."""
        pass


def make_button(rect, label, font, bg_color, text_color):
    """Small helper: returns (rect, label, font, bg_color, text_color) bundled
    so draw code and click-detection code can share one definition."""
    return {"rect": rect, "label": label, "font": font, "bg": bg_color, "fg": text_color}


def draw_button(surface, button, radius=14):
    import pygame

    pygame.draw.rect(surface, button["bg"], button["rect"], border_radius=radius)
    text_surf = button["font"].render(button["label"], True, button["fg"])
    text_rect = text_surf.get_rect(center=button["rect"].center)
    surface.blit(text_surf, text_rect)


def point_in_rect(pos, rect):
    return rect.collidepoint(pos)
