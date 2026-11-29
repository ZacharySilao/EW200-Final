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
    FireRune = ScaledFireRune.get_rect(center=(150,250))
    screen.blit(ScaledFireRune, FireRune)


    WaterSlabsrc = pygame.image.load("runeBlack_rectangle_sheet.png")
    WaterSlabcut = (150,172,50,86)
    WaterRune = WaterSlabsrc.subsurface(WaterSlabcut)
    ScaledWaterRune = pygame.transform.smoothscale_by(WaterRune,2)
    WaterRune = ScaledWaterRune.get_rect(center=(350,250))
    screen.blit(ScaledWaterRune, WaterRune)

