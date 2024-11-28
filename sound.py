import pygame
import time


pygame.mixer.init()

bullet_sound = pygame.mixer.Sound(file= 'sounds/laser-shot.mp3')
#bullet_sound = pygame.mixer.Sound(file= 'sounds/bullet-sound2.mp3')

bullet_sound.set_volume(0.2)


alien_hit_sound = pygame.mixer.Sound(file = 'sounds/alien_hit.mp3')

alien_hit_sound.set_volume(0.2)


def start_background_music():
    pygame.mixer.music.load('sounds/bullet-sound2.mp3')

    pygame.mixer.music.play(-1)
    pygame.mixer.music.rewind()
    pygame.mixer.music.set_pos(3)



def play_bullet_sound():


    bullet_sound.play(maxtime= 400) #adding an argument plays the sound more than once

    #print(bullet_sound.get_length())
    #print(pygame.mixer.get_num_channels())
    #print(pygame.mixer.find_channel())
    #print(bullet_sound.get_num_channels())
    #bullet_sound.set_volume(2)
    #print(self.bullet_sound.get_volume())


def play_alien_hit_sound():
    """plays sound when alien is hit"""

    alien_hit_sound.play(maxtime= 500)