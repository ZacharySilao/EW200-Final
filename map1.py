import pygame
TS = 64
WS = 10
def drawMap1(screen):
    
    map1BGsrc = pygame.image.load("platformPack_tilesheet.png")
    map1BGcut = (TS*3, TS*1, TS,TS)
    screen.fill((135, 161, 163))
    for x in range(WS):
        for y in range(WS):
            screen.blit(map1BGsrc,(x*TS,y*TS,),map1BGcut)
