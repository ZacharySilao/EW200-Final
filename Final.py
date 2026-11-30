import pygame
from firstscreen import drawFirstScreen
from secondscreen import drawSecondScreen
import math
from Character import character
from projectile import Projectile
from map1 import drawMap1
from zombie import Zombie
from ghost import Ghost
from gameoverscreen import drawGameOverScreen
pygame.init()
clock = pygame.time.Clock()
gamesound = pygame.mixer.Sound('bonk.mp3')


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
speed_boost = 2
waterboost = False
wall1 = pygame.Rect(80,144,64,192)
wall2 = pygame.Rect(512,304,64,192)
zombies = pygame.sprite.Group()
zombies.add(Zombie(100,540))
ghosts = pygame.sprite.Group()
ghosts.add(Ghost(540,100))
kills = 0
wave = 0
game_over = False
running = True
while running:
    drawMap1(screen)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            running = False
        
        character.handle_event(event)
      
#fire class      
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
                
#water class
        if _class == 'water':
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                character.angle = character.getangle(event.pos)
                radangle = math.radians(character.angle)
                vx = math.cos(radangle)*projSpeed
                vy = math.sin(radangle)*projSpeed
                projectiles.add(Projectile(character.position, vx, vy, character.angle, color = (0,100,255)))
            
            if pygame.mouse.get_pressed()[2]:
                waterboost = True
                character.speed_multiplier = speed_boost
                
            else:
                waterboost = False
                character.speed_multiplier = 1
                
    
    
    if waterboost == True: pygame.draw.circle(screen, (0,150,255), character.rect.center,30,3)
    
    old_position = character.position
    character.update()
    
    #flag
    if character.rect.colliderect(wall1) or character.rect.colliderect(wall2):
        character.position = old_position
        character.rect.center = old_position
        
    for zombie in zombies:
        for p in pygame.sprite.spritecollide(zombie, projectiles, True):
            if zombie.alive():
                zombie.take_damage(p.damage)
                if not zombie.alive(): kills += 1
    for ghost in ghosts:
        for p in pygame.sprite.spritecollide(ghost, projectiles, True):
            if ghost.alive():
                ghost.take_damage(p.damage)
                if not ghost.alive(): kills += 1
    if len(zombies) ==0 and len(ghosts) == 0:
        wave +=1
        if wave == 1:
            zombies.add(Zombie(100,540))
            ghosts.add(Ghost(540,100))
        elif wave == 2:
            zombies.add(Zombie(100,540))
            zombies.add(Zombie(540,540))
            ghosts.add(Ghost(540,100))
        elif wave == 3:
            zombies.add(Zombie(100,540))
            ghosts.add(Ghost(540,100))
            zombies.add(Zombie(540,540))
            ghosts.add(Ghost(100,100))
        else:
            game_over = True
            running = False
            
            
    
    
    
    
    projectiles.update()
    zombies.update(character.position,wall1,wall2)
    ghosts.update(character.position)
    for zombie in zombies:
        if character.rect.colliderect(zombie.rect):
            character.take_damage(1)
    for ghost in ghosts:
        if character.rect.colliderect(ghost.rect):
            character.take_damage(1)
    if character.health <= 0:
        print('game over')
        pygame.mixer.Sound.play(gamesound)
        game_over = True
        running = False
            
    pygame.draw.rect(screen,(150,100,60),wall1)
    pygame.draw.rect(screen,(150,100,60),wall2)
    projectiles.draw(screen)
    zombies.draw(screen)
    ghosts.draw(screen)
    screen.blit(character.image, character.rect)
    pygame.display.flip()
    clock.tick(60)
    
    
while game_over:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            game_over = False
    drawGameOverScreen(screen,kills)
    pygame.display.flip()
pygame.quit()