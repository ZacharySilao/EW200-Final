import pygame
from firstscreen import drawFirstScreen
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


screen.fill((135, 161, 163))
for x in range(WS):
    for y in range(WS):
        screen.blit(titleBGsrc,(x*TS,y*TS,),titleBGcut)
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
                pygame.draw.rect(screen,(0,255,0),[295,450,50,50])
                print("fire rune")
    
      
    screen.blit(ScaledFireRune, FireRune)
    pygame.display.flip()
    

pygame.quit()