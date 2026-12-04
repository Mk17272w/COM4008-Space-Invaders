import pygame
pygame.init()

#Screen 
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Space invader")
font = pygame.font.Font(None, 36)

# Test variables

running = True
clock = pygame.time.Clock()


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

    # Fire PLAYER bullet if SPACE key pressed

    # Move player bullets

    # Move aliens

    # Boss level logic

    # Move enemy bullets

    # Check bullet collisions with aliens

    # Check bullet collisions with boss 

    # Check enemy bullets hitting player

    # Remove destroyed aliens

    # Spawn next wave if all aliens destroyed

    # Update score

    # Update lives display

    # Check win condition

    # Check game over condition

    # Draw background

    # Draw player

    # Draw bullets

    # Draw aliens

    # Draw boss (later)

    # Draw UI (score, lives, wave number)

    # Update screen
    pygame.display.update()
    clock.tick(60)
    # Control FPS
