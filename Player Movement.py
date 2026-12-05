import pygame
pygame.init()

#Screen 
screen= pygame.display.set_mode((800, 600))
pygame.display.set_caption("Space invader")
font = pygame.font.Font(None, 36)

#player sprite

#Player
player_lives = 3
player_x = 370
player_y = 500
player_speed = 5

#player respawn
spawn_x = 370
spawn_y = 500
player_invulnerable = False
respawn_timer = 0

clock = pygame.time.Clock()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        if event.type == pygame.KEYDOWN:
            print(event.key) #death test for the player + check if keys are registering

            if event.key == pygame.K_k:
                player_lives -= 1

                if player_lives > 0: # spawn coordniates upon death
                    player_x = spawn_x
                    player_y = spawn_y

                    player_invulnerable = True
                    respawn_timer = 120 # 2s on immmunity 
                else:
                    running = False # game ends upon player death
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

    screen.fill((0,0,0))

    pygame.draw.rect(screen, (255, 255, 255,), (player_x, player_y, 64,64))

    #display for player health
    lives_text = font.render(f"Lives: {player_lives}", True, (255, 255, 255))
    screen .blit(lives_text, (10, 10))
    
    pygame.display.update()
    clock.tick(60)

pygame.quit()

