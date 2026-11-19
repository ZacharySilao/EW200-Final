import pygame
from firstscreen import drawFirstScreen
from secondscreen import drawSecondScreen
import math
from Character import character
from projectile import Projectile
pygame.init()
clock = pygame.time.Clock()


TS = 64
WS = 10 #number of tiles

screen = pygame.display.set_mode((WS*TS,WS*TS))
pygame.display.set_caption("Mage Crawl")
#first screen
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            running = False
    drawFirstScreen(screen)
    pygame.display.flip()


select = False
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE and select == True:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_1:
                select = True
                print("fire rune")
    
    drawSecondScreen(screen)
    if select == True: pygame.draw.rect(screen,(0,255,0),[295,450,50,50])
    pygame.display.flip()


character = character((int(WS*TS/2),int(WS*TS/2)))
projectiles = pygame.sprite.Group()
projSpeed = 8
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            running = False
        
        character.handle_event(event)
            
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            character.angle = character.getangle(event.pos)
            radangle = math.radians(character.angle)
            vx = math.cos(radangle)*projSpeed
            vy = math.sin(radangle)*projSpeed
            projectiles.add(Projectile(character.position, vx, vy, character.angle))
    character.update()
    projectiles.update()       
            
    screen.fill((255,255,0))
    projectiles.draw(screen)
    screen.blit(character.image, character.rect)
    pygame.display.flip()
    clock.tick(60)
    
pygame.quit()