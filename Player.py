import pygame
import math

class Player(pygame.sprite.Sprite):
    def __init__(self, position):
        super().__init__()
        
        self.image = pygame.Surface((40,40))
        self.image.fill((120,81,169))
        self.pos = pos
        self.rect = self.image.get_rect(center=pos)
        self.speed = 4
        self.angle = 0
    
        