import pygame
pygame.init()

#Screen 
screen= pygame.display.set_mode((800, 600))
pygame.display.set_caption("Space invader")

#Player sprite
player_image = pygame.image.load("play.png").convert_alpha()
player_image = pygame.transform.scale(player_image, (100, 100))

#player pposition and speed
player_x = 370
player_y = 500
player_speed = 5

clock = pygame.time.Clock()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    screen.fill((0,0,0)) 
    screen.blit(player_image, (player_x, player_y))

    #Player border 
    if player_x <0:
        player_x = 0
        
    if player_x > 736:  
        player_x = 736


    pygame.display.update()
    clock.tick(60)

pygame.quit()
