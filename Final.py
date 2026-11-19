import pygame
from firstscreen import drawFirstScreen
from secondscreen import drawSecondScreen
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



running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            running = False
    screen.fill((255,255,0))
    pygame.display.flip()

pygame.quit()