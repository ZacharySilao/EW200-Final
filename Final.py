import pygame
from firstscreen import drawFirstScreen
from secondscreen import drawSecondScreen
import math
from Character import character
from projectile import Projectile
from map1 import drawMap1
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




class_select = {
    'fire': [100,350,100,25],
    'water':[300,350,100,25],
    }

_class = None
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE and _class is not None:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_1:
                _class = 'fire'
                print("fire rune")

        if event.type == pygame.KEYDOWN and event.key == pygame.K_2:
                _class = 'water'
                print("water rune")

    
    drawSecondScreen(screen)
    if _class is not None:
        pygame.draw.rect(screen,(0,255,0), class_select[_class])
    pygame.display.flip()



character = character((int(WS*TS/2),int(WS*TS/2)))
projectiles = pygame.sprite.Group()
projSpeed = 8
overheat_count = 0
overheat = False
overheat_start = 0
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            running = False
        
        character.handle_event(event)
      
      
        if _class == 'fire':      
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and overheat != True:
                overheat_count+=1
                character.angle = character.getangle(event.pos)
                radangle = math.radians(character.angle)
                vx = math.cos(radangle)*projSpeed
                vy = math.sin(radangle)*projSpeed
                projectiles.add(Projectile(character.position, vx, vy, character.angle))
                if overheat_count >= 5:
                    print('overheat')
                    overheat = True
                    overheat_start = pygame.time.get_ticks()
                
            if overheat == True and (pygame.time.get_ticks() - overheat_start >= 3000):
                print('overheat over')
                overheat_count = 0
                overheat = False
            
            if pygame.mouse.get_pressed()[2]:
                print('SPRAY')
                character.angle = character.getangle(pygame.mouse.get_pos())
                radangle = math.radians(character.angle)
                vx = math.cos(radangle)*projSpeed
                vy = math.sin(radangle)*projSpeed
                projectiles.add(Projectile(character.position, vx, vy, character.angle))
                
            
    character.update()
    projectiles.update()       
            
    drawMap1(screen)
    projectiles.draw(screen)
    screen.blit(character.image, character.rect)
    pygame.display.flip()
    clock.tick(60)
    
pygame.quit()