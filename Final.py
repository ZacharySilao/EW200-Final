import pygame

pygame.init()
clock = pygame.time.Clock()


TS = 64
WS = 10 #number of tiles

screen = pygame.display.set_mode((WS*TS,WS*TS))
pygame.display.set_caption("Mage Crawl")

titleBGsrc = pygame.image.load("platformPack_tilesheet.png")
titleBGcut = (TS*3, TS*4, TS,TS)

screen.fill((135, 161, 163))
for x in range(WS):
    for y in range(WS):
      screen.blit(titleBGsrc,(x*TS,y*TS,),titleBGcut)
  

running = True
while running:
    pygame.display.flip()
    

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            running = False
    
    

pygame.quit()