import sys
from time import sleep
import pygame

from settings import Settings
from ship import Ship
from bullet import Bullet
from alien import Alien
from game_stats import GameStats
from button import Button
from scoreboard import Scoreboard

import sound

class AlienInvasion:
    """Overall class to manage game """

    def __init__(self):
        """initialize game, and create resources"""
        pygame.init()
        pygame.mixer.init() #for sounds

        #self.clock = pygame.time.Clock()

        self.settings = Settings()

        self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height)) #surface: displayed game element

        # self.screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN) #to run in fullscreen
        # self.settings.screen_width = self.screen.get_rect().width
        # self.settings.screen_height = self.screen.get_rect().height

        pygame.display.set_caption("Alien Invasion")

        self.stats = GameStats(self) #instance to store stats
        self.sb = Scoreboard(self)

        self.ship = Ship(self) #self refers to the current instance of alien invasion
        self.bullets = pygame.sprite.Group() #new sprite(unrelated to the file bullet)
        self.aliens = pygame.sprite.Group()

        self._create_fleet()

        self.play_button = Button(self, "Play")

        self.easy_mode_button = Button(self, "  easy mode")
        self.easy_mode_button.rect.midleft = (10, self.settings.screen_height/2)
        self.easy_mode_button.msg_image_rect.midleft = (10, self.settings.screen_height/2)

        self.hard_mode_button = Button(self, "hard mode  ")
        self.hard_mode_button.rect.midright = (self.settings.screen_width - 10, self.settings.screen_height/2)
        self.hard_mode_button.msg_image_rect.midright = (self.settings.screen_width - 10, self.settings.screen_height/2)

        # if self.stats.game_active:
        #     sound.start_background_music()

        # self.bg_image = pygame.transform.scale(pygame.image.load('images/hitler.jpg'), (self.settings.screen_width,
        #                                                                                 self.settings.screen_height))

    def run_game(self):
        """Start main loop of the game"""
        while True:
            self._check_events()
            if self.stats.game_active:
                self.ship.update()
                self._update_bullets()
                self._update_aliens()
            self._update_screen()
            #self.clock.tick(300)


    def _create_fleet(self):
        """create the fleet of aliens"""
        #create an alien and fond the number of aliens in a row
        #space between 2 aliens is one alien width
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size
        available_space_x = self.settings.screen_width - (2 * alien_width)
        number_aliens_x = available_space_x // (2 * alien_width)

        #number of rows
        ship_height = self.ship.rect.height
        available_space_y = (self.settings.screen_height - (3 * alien_height)
                             - ship_height)
        number_rows = available_space_y // (2 * alien_height)

        #create the full fleet of aliens
        for row_number in range(number_rows):
            for alien_number in range(number_aliens_x): #this gives numbers
                self._create_alien(alien_number, row_number)


    def _create_alien(self, alien_number, row_number):
        """create an alien and place it in the row"""
        alien = Alien(self)  # we need to make the alien in the for loop so we can have more than one alien
        alien_width, alien_height = alien.rect.size
        alien.x = alien_width + 2 * alien_width * alien_number
        alien.rect.x = alien.x
        alien.rect.y = alien.rect.height + 2 * alien.rect.height * row_number
        self.aliens.add(alien)



    def _check_events(self):
        """watch keyboard and mouse events"""
        for event in pygame.event.get():  # event loop(event: action taken by user)
            #pygame.event.get() stores all user input during a loop iteration and stores them in a list
            if event.type == pygame.QUIT:  # QUIT is the 'x' button on the top right of game screen
                sys.exit()

            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos() #gets tuple with mouse coordinates (x,y)
                self._check_play_button(mouse_pos)


    def _check_play_button(self, mouse_pos):
        """starts new game when player clicks Play"""
        button_clicked = self.play_button.rect.collidepoint(mouse_pos)
        if button_clicked and not self.stats.game_active: #game_active is true during the game so the code will not execute even if we press the area of the button
            # if game is active, nothing happens when you click the button
            self.settings.initialize_dynamic_settings()
            self._start_game()

        easy_button_clicked = self.easy_mode_button.rect.collidepoint(mouse_pos)
        if easy_button_clicked and not self.stats.game_active:
            self.settings.initialize_easy_mode_dynamic_settings()
            self._start_game()

        hard_button_clicked = self.hard_mode_button.rect.collidepoint(mouse_pos)
        if hard_button_clicked and not self.stats.game_active:
            self.settings.initialize_hard_mode_settings()
            self._start_game()


    def _check_keydown_events(self, event):
        """respond to keypresses"""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_q or event.key == pygame.K_ESCAPE:
            self.sb.save_high_score()
            sys.exit()
        elif event.key == pygame.K_SPACE and self.stats.game_active: #could be done better
            self._fire_bullet()
        elif event.key == pygame.K_p:
            self._start_game()


    def _start_game(self):
        """starts new game"""
        #sound.start_background_music()


        # reset game statistics
        self.stats.reset_stats()
        sleep(0.5)
        self.stats.game_active = True

        # self.sb.prep_score()
        # self.sb.prep_level()
        # self.sb.prep_ships()

        self.sb.prep_images()


        # get rid of any remaining aliens and bullets
        self.aliens.empty()
        self.bullets.empty()

        # create new fleet and center ship
        self._create_fleet()
        self.ship.center_ship()

        # make mouse cursor invisible
        pygame.mouse.set_visible(False)

    def _check_keyup_events(self, event):
        """respond to key releases"""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False



    def _fire_bullet(self):
        """Create a new bullet and add it to the bullets group"""
        if len(self.bullets) < self.settings.bullets_allowed:
            sound.play_bullet_sound()
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)


    def _update_bullets(self):
        """update position of bullets and get rid of old bullets"""
        #update positions
        self.bullets.update()

        # get rid of bullets that have disappeared
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)

        self._check_bullet_alien_collisions()

    def _check_bullet_alien_collisions(self):
        """respond to bullet alien collisions"""
        #remove bullets and aliens that have collided
        collisions = pygame.sprite.groupcollide(
            self.bullets, self.aliens, True, True)

        if collisions:
            #print(collisions)
            sound.play_alien_hit_sound() #alien sound
            for aliens in collisions.values(): #aliens is a list of all hit aliens
                self.stats.score += self.settings.alien_points * len(aliens)
            self.sb.prep_score()
            self.sb.check_high_score()

        if not self.aliens:
            self.start_new_level() #created after finishing full game


    def start_new_level(self):
        """starts new level when the alien fleet is destroyed"""
        # destroy existing bullets and create new fleet
        self.bullets.empty()
        self._create_fleet()
        self.settings.increase_speed()

        # increase level
        self.stats.level += 1
        self.sb.prep_level()
        print(self.settings.alien_points)


    def _check_fleet_edges(self):
        """respond if any aliens reach an edge"""
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self):
        """drop the entire fleet and change the fleet's direction"""
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1


    def _update_aliens(self):
        """
        check if the fleet is at an edge,
        then update position of all aliens in the fleet
        """
        self._check_fleet_edges()
        self.aliens.update()

        #look for alien-ship collisions
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()
        self._check_alien_bottom()

    def _check_alien_bottom(self):
        """check if any aliens reached the bottom of the screen"""
        screen_rect = self.screen.get_rect()
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= screen_rect.bottom:
                self._ship_hit()
                break

    def _ship_hit(self):
        """respond to the ship being hit"""

        if self.stats.ships_left > 1:
            # decrement ships left and update scoreboard
            self.stats.ships_left -= 1
            self.sb.prep_ships()

            #remove bullets and aliens
            self.aliens.empty()
            self.bullets.empty()

            #create new fleet and center the ship
            self._create_fleet()
            self.ship.center_ship()

            sleep(0.5)
        else:
            self.stats.game_active = False
            pygame.mouse.set_visible(True)

    def _update_screen(self):
        """update images on the screen, and flip to the new screen"""
        # Redraw the screen during each pass through the loop
        self.screen.fill(self.settings.bg_color)



        #self.screen.blit(self.bg_image, self.screen.get_rect())

        self.ship.blitme()

        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        self.aliens.draw(self.screen)

        self.sb.show_score()

        #draw the play button if the game is inactive
        if not self.stats.game_active:
            self.play_button.draw_button()
            self.easy_mode_button.draw_button()
            self.hard_mode_button.draw_button()

        # make the most recently drawn screen visible
        pygame.display.flip()


if __name__ == '__main__':
    #make a game instance and run the game
    ai = AlienInvasion()
    ai.run_game()
