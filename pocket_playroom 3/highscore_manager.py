"""
Tiny wrapper around a highscores.json file, one entry per game id.
"""

import json
import os

SAVE_PATH = os.path.join(os.path.dirname(__file__), "highscores.json")


class HighScoreManager:
    def __init__(self):
        self.scores = {}
        self._load()

    def _load(self):
        if os.path.exists(SAVE_PATH):
            try:
                with open(SAVE_PATH, "r") as f:
                    self.scores = json.load(f)
            except (json.JSONDecodeError, OSError):
                self.scores = {}
        else:
            self.scores = {}

    def _save(self):
        try:
            with open(SAVE_PATH, "w") as f:
                json.dump(self.scores, f)
        except OSError:
            pass  # not fatal - worst case the score just doesn't persist

    def get(self, game_id):
        return self.scores.get(game_id, 0)

    def submit(self, game_id, score):
        """Save `score` as the new high score for game_id if it beats the old one.
        Returns True if it's a new high score."""
        if score > self.get(game_id):
            self.scores[game_id] = score
            self._save()
            return True
        return False
