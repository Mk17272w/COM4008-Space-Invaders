import pygame
pygame.init()

import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

player_x = 370
player_y = 500
player_speed = 5

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Check keys
    keys = pygame.key.get_pressed()

    if keys[pygame.K_a]:  # Left
        player_x -= player_speed

    if keys[pygame.K_LEFT]:
         player_x -= player_speed

    if keys[pygame.K_d]:  # Right
        player_x += player_speed

    if keys[pygame.K_RIGHT]:  # Right
            player_x += player_speed
       

    