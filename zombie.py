import pygame

class Zombie(pygame.sprite.Sprite):
        
    def __init__(self,x,y):
        super().__init__()
        
        zombiesrc = pygame.image.load("Mobstilesheet.png").convert_alpha()
        Zombiecut = (395,523,42,42)
        
        self.image = pygame.Surface((42,42), pygame.SRCALPHA)
        self.image.blit(zombiesrc, (0,0), Zombiecut)
        self.rect = self.image.get_rect(center=(x,y))
            
        self.speed = 1
        self.health = 5
        
    def take_damage(self,amount):
        self.health -= amount
        if self.health<= 0:
            self.kill()
            
    def update(self, target, wall1, wall2):
        targetx, targety = target
        oldx = self.rect.x
        old_position = self.rect.center
            
        if self.rect.centerx < targetx: self.rect.x +=self.speed
        if self.rect.centerx >targetx: self.rect.x -= self.speed
        if self.rect.centery < targety: self.rect.y +=self.speed
        if self.rect.centery >targety: self.rect.y -= self.speed
        
        if self.rect.colliderect(wall1) or self.rect.colliderect(wall2):
            self.rect.center = old_position
                
    def draw(self, screen):
        screen.blit(self.image, self.rect)
            
            