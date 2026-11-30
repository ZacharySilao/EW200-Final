import pygame

def drawGameOverScreen(screen, kills):
    
    screen.fill((30,20,40))
    
    titleFont = pygame.font.Font("Noticed Display Font Trial.otf",90)
    title = titleFont.render('Game Over', True, (120,81,169))
    titlerect = title.get_rect()
    titlerect.center = (320,230)
    screen.blit(title,titlerect)
    
    killFont = pygame.font.Font("Noticed Display Font Trial.otf", 40)
    killtext = killFont.render('Monsters killed: ' + str(kills), True, (230,230,230))
    killrect = killtext.get_rect()
    killrect.center = (320,320)
    screen.blit(killtext,killrect)
    
    subFont = pygame.font.Font("Noticed Display Font Trial.otf",25)
    subtitle = subFont.render('Space to Quit', True, (120,81,169))
    subrect = subtitle.get_rect()
    subrect.center = (320, 390)
    screen.blit(subtitle, subrect)
    