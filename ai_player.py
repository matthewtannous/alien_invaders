import pygame

from random import random

from alien_invasion import AlienInvasion

class AIPlayer:


    def __init__(self, ai_game):
        """play the game automatically"""

        self.ai_game = ai_game

        #get the full fleet size
        self.initial_fleet_size = len(self.ai_game.aliens)

    def run_game(self):
        self.ai_game.stats.game_active = True
        pygame.mouse.set_visible(False)

        self.ai_game.settings.initialize_dynamic_settings()

        #speed up the game for development work
        self._modify_speed(1)



        while True:
            self.ai_game._check_events()
            self._implement_strategy()

            if self.ai_game.stats.game_active:

                self.ai_game.ship.update()
                self.ai_game._update_bullets()
                self.ai_game._update_aliens()

            self.ai_game._update_screen()

    def _implement_strategy(self):
        """implement an automated strategy to play the game"""

        target_alien = self._get_target_alien()

        #move ship toward target alien

        ship = self.ai_game.ship

        #original ship code
        # if ship.rect.x < target_alien.rect.x:
        #     ship.moving_right = True
        #     ship.moving_left = False
        # elif ship.rect.x > target_alien.rect.x:
        #     ship.moving_right = False
        #     ship.moving_left = True


        if ship.rect.x < target_alien.rect.x - 20:
            ship.moving_right = True
            ship.moving_left = False
        # if ship.rect.x < target_alien.rect.x:
        #     ship.moving_right = True
        #     ship.moving_left = False
        elif ship.rect.x > target_alien.rect.x + 20:
            ship.moving_right = False
            ship.moving_left = True
        else:
            ship.moving_right = False
            ship.moving_left = False




        # #sweep right and left until 2/3 of the fleet is destroyed, then don't move
        # if len(self.ai_game.aliens) > self.initial_fleet_size / 3:
        #     self._sweep_right_left()
        # else:
        #     self.ai_game.ship.moving_right = False
        #     self.ai_game.ship.moving_left = False


        #fire a bullet whenever possible
        self._fire_bullet()

    def _get_target_alien(self):
        """get specific alien to target"""
        #get the right-bottom alien

        target_alien = self.ai_game.aliens.sprites()[0]

        for alien in self.ai_game.aliens.sprites():
            if alien.rect.y > target_alien.rect.y:
                #the alien is lower than target_alien

                target_alien = alien
            elif alien.rect.y < target_alien.rect.y:
                #the alien is above target_alien
                continue

            elif alien.rect.x > target_alien.rect.x:
                #the alien is in the same row but farther right
                target_alien = alien

        return target_alien


    def _fire_bullet(self):
        """fire bullets randomly"""
        firing_frequency = 1

        if random() < firing_frequency:
            self.ai_game._fire_bullet()



    def _sweep_right_left(self):
        """sweep the ship left and right continuously"""
        ship = self.ai_game.ship
        screen_rect = self.ai_game.screen.get_rect()

        if not ship.moving_right and not ship.moving_left:
            # ship has not started to move, move it to the right
            ship.moving_right = True

        elif ship.moving_right and ship.rect.right > screen_rect.right - 10:
            # ship will hit right edge, move left
            ship.moving_right = False
            ship.moving_left = True

        elif ship.moving_left and ship.rect.left < 10:
            ship.moving_left = False
            ship.moving_right = True

    def _modify_speed(self, speed_factor):
        self.ai_game.settings.ship_speed *= speed_factor
        self.ai_game.settings.bullet_speed *= speed_factor
        self.ai_game.settings.alien_speed *= speed_factor


if __name__ == '__main__':
    ai_game = AlienInvasion()

    ai_player = AIPlayer(ai_game)
    ai_player.run_game()