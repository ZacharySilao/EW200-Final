import pygame

pygame.init()
clock = pygame.time.Clock()


TS = 64
WS = 10 #number of tiles

screen = pygame.display.set_mode((WS*TS,WS*TS))
pygame.display.set_caption("Mage Crawl")

titleBGsrc = pygame.image.load("platformPack_tile040.png")
titleBGcut = (TS*6, 8*TS, TS,TS)


screen.blit(titleBGsrc,(300,300,),titleBGcut)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            running = False
    
    
    pygame.display.flip()

pygame.quit()