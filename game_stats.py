class GameStats:
    """track statistics for alien invasion"""

    def __init__(self, ai_game):
        """initialize statistics"""

        self.settings = ai_game.settings
        self.reset_stats()

        self.game_active = False
        try:
            with open('highscore.txt') as f:
                try:
                    self.high_score = int(f.read())
                except ValueError:
                    self.high_score = 0
        except FileNotFoundError:
            self.high_score = 0


        #self.high_score = 0

    def reset_stats(self):
        """Initialize statistics that can change throughout the game"""
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1
