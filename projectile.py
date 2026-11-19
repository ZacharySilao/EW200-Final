import pygame

class Projectile(pygame.sprite.Sprite):
    
    def __init__(self,position, vx, vy, angle):
        super().__init__()
        
        self.origimage = pygame.Surface((16,8))
        self.origimage.fill((255,0,0))
        self.image = pygame.transform.rotate(self.origimage, -angle)
        self.rect = self.image.get_rect(center = position)
        
        self.x = float(position[0])
        self.y = float(position[1])
        self.vx = vx
        self.vy = vy
    
    
    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.rect.centerx = int(self.x)
        self.rect.centery = int(self.y)
        
        