import pygame
TS = 64
WS = 10 #number of tiles

def drawSecondScreen(screen):
    titleBGsrc = pygame.image.load("platformPack_tilesheet.png")
    titleBGcut = (TS*3, TS*4, TS,TS)
    screen.fill((135, 161, 163))
    for x in range(WS):
        for y in range(WS):
            screen.blit(titleBGsrc,(x*TS,y*TS,),titleBGcut)
              

    FireSlabsrc = pygame.image.load("runeBlack_rectangle_sheet.png")
    FireSlabcut = (0,258,50,86)
    FireRune = FireSlabsrc.subsurface(FireSlabcut)
    ScaledFireRune = pygame.transform.smoothscale_by(FireRune,2)
    FireRune = ScaledFireRune.get_rect(center=(320,320))
    screen.blit(ScaledFireRune, FireRune)

