import pygame
pygame.init()

#Screen 
Screen= pygame.display.set_mode((800, 600))
pygame.display.set_caption("Space invader")

#Player
player_x = 370
player_y = 500
player_speed = 5

clock = pygame.time.Clock()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Check keys
    keys = pygame.key.get_pressed()
    # Left controls 
    if keys[pygame.K_a] or keys[pygame.K_LEFT]:
        player_x -= player_speed
    # Right controls 
    if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
        player_x += player_speed

    #Player border 
    if player_x <0:
        player_x = 0
        
    if player_x > 736:  
        player_x = 736

    Screen.fill((0,0,0))

    pygame.draw.rect(Screen, (255, 255, 255,), (player_x, player_y), 64,64))

    pygame.display.update()
    clock.tick(60)

pygame.quit()

