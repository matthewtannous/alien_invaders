class Settings:
    """a class to store all game settings"""

    def __init__(self):
        """initialize the game's static settings"""

        #Screen settings
        self.screen_width = 1200
        self.screen_height = 790
        self.bg_color = (230, 230, 230)

        #ship settings
        self.ship_limit = 3

        #bullet settings
        self.bullet_width = 6
        self.bullet_height = 25
        self.bullet_color = (255, 60, 60)
        self.bullets_allowed = 3

        #alien settings
        self.fleet_drop_speed = 10

        #how quickly the game speeds up
        self.speedup_scale = 1.2

        #how quickly the alien point values increase
        self.score_scale = 1.5


        #self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        """initialize settings that change throughout the game"""

        self.ship_speed = .85
        self.bullet_speed = 1.3
        self.alien_speed = 1.0

        #fleet direction is 1 for right, -1 for left
        self.fleet_direction = 1

        # scoring
        self.alien_points = 50

    def initialize_easy_mode_dynamic_settings(self):
        """initialize settings that change for easy mode """
        self.ship_speed = 1
        self.bullet_speed = 1.4
        self.alien_speed = .75

        # fleet direction is 1 for right, -1 for left
        self.fleet_direction = 1

        # scoring
        self.alien_points = 25


    def initialize_hard_mode_settings(self):
        """"initialize settings for hard mode"""
        self.ship_speed = 1.2
        self.bullet_speed = 2
        self.alien_speed = 1.25

        # fleet direction is 1 for right, -1 for left
        self.fleet_direction = 1

        # scoring
        self.alien_points = 75



    def increase_speed(self):
        """increase speed settings and alien point values"""
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale

        self.alien_points = int(self.alien_points * self.score_scale)
        #print(self.alien_points)

