import pygame

class Ghost(pygame.sprite.Sprite):
    
    def __init__(self,x,y):
        super().__init__()
        
        ghostsrc = pygame.image.load("Mobstilesheet.png").convert_alpha()
        Ghostcut = (139,523,42,42)
        
        self.image = pygame.Surface((42,42), pygame.SRCALPHA)
        self.image.blit(ghostsrc,(0,0), Ghostcut)
        self.rect = self.image.get_rect(center=(x,y))
        self.speed = 2
        self.health = 3
    
    def take_damage(self, amount):
        self.health -= amount
        if self.health <= 0:
            self.kill()
    def update(self, target):
        targetx,targety = target
        
        if self.rect.centerx < targetx: self.rect.x += self.speed
        if self.rect.centerx > targetx: self.rect.x -= self.speed
        if self.rect.centery < targety: self.rect.y += self.speed
        if self.rect.centery > targety: self.rect.y -= self.speed
        
    def draw(self, screen):
        screen.blit(self.image, self.rect)
        
        
        
        
        