import pygame
pygame.init()

player = 370
player_speed = 5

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
    if keys[pygame.K_d] or keys[pygame.K_RIGHT:
        player_x += player_speed
       

    
