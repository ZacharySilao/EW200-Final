import pygame

pygame.init()
clock = pygame.time.Clock()
screen = pygame.display.set_mode((640,640))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            running = False
    screen.fill((0,255,0))
    
    pygame.display.flip()

pygame.quit()