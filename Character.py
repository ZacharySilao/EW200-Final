import pygame
import math

class character(pygame.sprite.Sprite):
    def __init__(self, position):
        super().__init__()
        
        self.origimage = pygame.image.load("character.png").convert_alpha()
        self.image = self.origimage
        self.position = position
        self.rect = self.image.get_rect(center=position)
        self.speed = 2
        self.speedx = 0
        self.speedy = 0
        self.angle = 0
        self.mousepos = position
        self.speed_multiplier = 1
        self.health = 5
        
        
    def handle_event(self,event):
        if event.type == pygame.MOUSEMOTION:
            self.mousepos = event.pos
            self.angle = self.getangle(self.mousepos)
            self.image = pygame.transform.rotate(self.origimage, -self.angle)
            self.rect = self.image.get_rect(center = self.position)
            
            
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_a: self.speedx -= self.speed
            if event.key == pygame.K_d: self.speedx += self.speed
            if event.key == pygame.K_w: self.speedy -= self.speed
            if event.key == pygame.K_s: self.speedy += self.speed
        
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_a: self.speedx += self.speed
            if event.key == pygame.K_d: self.speedx -= self.speed
            if event.key == pygame.K_w: self.speedy += self.speed
            if event.key == pygame.K_s: self.speedy -= self.speed
        
 
    
    def update(self):
        
        self.rect.x += int(self.speedx * self.speed_multiplier)
        self.rect.y += int(self.speedy * self.speed_multiplier)
        
        if self.rect.left <0:self.rect.left =0
        if self.rect.right > 640:self.rect.right = 640
        if self.rect.top < 0:self.rect.top = 0
        if self.rect.bottom > 640:self.rect.bottom = 640
            
        
        self.position = self.rect.center
        
        self.angle = self.getangle(self.mousepos)
        self.image = pygame.transform.rotate(self.origimage, -self.angle)
        self.rect = self.image.get_rect(center = self.position)
    
    def getangle(self,mousepos):
        characterx, charactery = self.position
        cursorx, cursory = mousepos
        deltax = cursorx - characterx
        deltay = cursory - charactery
        
        radangle = math.atan2(deltay,deltax)
        return math.degrees(radangle)
        
    def take_damage(self, amount):
        self.health -= amount