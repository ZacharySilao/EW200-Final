import pygame

class Projectile(pygame.sprite.Sprite):
    
    def __init__(self,position, vx, vy, angle, size = (16,8), color = (255,0,0), damage = 1):
        super().__init__()
        
        self.origimage = pygame.Surface(size)
        self.origimage.fill(color)
        self.image = pygame.transform.rotate(self.origimage, -angle)
        self.rect = self.image.get_rect(center = position)
        
        self.x = float(position[0])
        self.y = float(position[1])
        self.vx = vx
        self.vy = vy
        self.damage = damage
    
    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.rect.centerx = int(self.x)
        self.rect.centery = int(self.y)
        
        