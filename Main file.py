import pygame
import random
import time

from projectiles import (
    fire_player_bullet,
    update_alien_shooting,
    check_bullets_hit_aliens,
    check_bullets_hit_player,
)
from barriers import BarrierField
pygame.init() 

#Screen 
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Space invader")
font = pygame.font.Font(None, 36)

# sprites
player_image = pygame.image.load("play.png").convert_alpha()
player_image = pygame.transform.scale(player_image, (99, 99))

green_alien_image = pygame.image.load("green alien.png").convert_alpha()
green_alien_image = pygame.transform.scale(green_alien_image, (80, 80))

blue_alien_image = pygame.image.load("blue alien.png").convert_alpha()
blue_alien_image = pygame.transform.scale(blue_alien_image, (80, 80))

yellow_alien_image = pygame.image.load("Yellow alien.png").convert_alpha()
yellow_alien_image = pygame.transform.scale(yellow_alien_image, (80, 80))

screen_width = screen.get_width()
screen_height = screen.get_height()

#Player
player_lives = 100
player_x = 370
player_y = 459
player_speed = 10

#PLayer respawn
spawn_x = 370
spawn_y = 459
player_invulnerable = False
respawn_timer = 0

#Alien variables
Alien_Width = 80
Alien_Height = 80
Alien_speed = 5
Alien_direction = 1
Current_Wave = 1
Max_Waves = 3

clock = pygame.time.Clock()
Alien_types = [ # List for alien types 
    {
                
        "Image": yellow_alien_image,
        "Health": 1,
        "Speed": 1.5,
        "Points": 5 
    },
    {
        "Image": blue_alien_image,
        "Health": 1,
        "Speed": 1.2,
        "Points": 10 
    },
    {
        "Image": green_alien_image,
        "Health": 1,
        "Speed": 1,
        "Points": 15 
    },
]
class Alien:
    def __init__(self, x, y, Alien_type):
        self.x = x 
        self.y = y
        self.width = 80
        self.height = 80
    
        self.image = Alien_type["Image"]
        self.health = Alien_type["Health"]
        self.speed = Alien_type["Speed"]
        self.points = Alien_type["Points"]
    
def create_wave(wave_number): # wave creation for aliens 
    Aliens_list = []
    rows = 2 + wave_number
    cols = 5
    
    for row in range(rows):
        Alien_type = Alien_types[ # spawns aliens on row number
            min(row, len(Alien_types)-1) # stops having more rows than alien types
        ]

        for col in range(cols):
            New_Alien = Alien(
                100 + col * 80, #spread aliens across the screen
                50 + row * 60, # adds aliens down
                Alien_type
            )
            Aliens_list.append(New_Alien)
    return Aliens_list 

Aliens = create_wave(Current_Wave)
Starting_Aliens = len(Aliens)

player_bullets = pygame.sprite.Group()
Alien_bullets = pygame.sprite.Group()
barriers = BarrierField()
Alien_shot_timer = 0
score = 0

running = True
while running:
    screen.fill((0, 0, 0))
    clock.tick(60)
    
    #Event
    for event in pygame.event.get():
            if event.type == pygame.QUIT:
                 running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    fire_player_bullet(
                    player_x + player_image.get_width() // 2, # centre player
                    player_y, 
                    player_bullets
                )
    #controls 
    keys = pygame.key.get_pressed()

    if keys[pygame.K_a] or keys[pygame.K_LEFT]: # left control 
        player_x -= player_speed

    if keys[pygame.K_d] or keys[pygame.K_RIGHT]: # right control
        player_x += player_speed

    #shooting update 
    hits = check_bullets_hit_aliens(player_bullets, Aliens)
    player_bullets.update()
    score += hits * 15

    #Alien Shooting + collision
    Alien_shot_timer = update_alien_shooting(Aliens, Alien_bullets, Alien_shot_timer)    
    Alien_bullets.update() 
    barriers.check_collisions(player_bullets, Alien_bullets)
    
    if check_bullets_hit_player(Alien_bullets,player_x,player_y):
        player_lives -= 1
        player_x = spawn_x
        player_y = spawn_y

    #player death
    if player_lives <= 0:
        screen.fill((0, 0, 0))
        text = font.render("Game Over", True, (255, 0, 0)) # show a game over screen 
        screen.blit(text, (330, 270))
        pygame.display.update()
        pygame.time.wait(3000)
        running = False

    # Wave 
    if not Aliens:
        Current_Wave += 1

        if Current_Wave <= Max_Waves: #  checks wave
            Aliens = create_wave(Current_Wave)
            Starting_Aliens = len(Aliens)
            Alien_direction = 1
        else:
            text = font.render("You Win!", True, (0, 255, 0))
            screen.fill((0, 0, 0,))
            screen.blit(text, (330, 270))
            pygame.display.update()
            pygame.time.wait(1500)
            running = False

    #player border 
    if player_x <0:
            player_x = 0
    if player_x > 800 - player_image.get_width():  
        player_x = 800 - player_image.get_width()  
    
    move_down = False
    # Increase speed as aliens die
    Alien_speed = 2 + (Starting_Aliens - len(Aliens)) * 0.2
     
    #aliens move
    for alien in Aliens:    
        alien.x += Alien_speed * alien.speed * Alien_direction # if the aliens alive multiply then (speed x direction)
        if alien.y + Alien_Height >= player_y:
             running = False

        # check aliens dont are withing the screen boundary
        if alien.x <= 0:
            move_down = True
        if alien.x + Alien_Width >= screen.get_width():
            move_down = True    

    # Aliens change their direction
    if move_down:
            Alien_direction *= -1 
            #makes them move down
            for alien in Aliens:
               alien.y += 20

    ##draws
    for alien in Aliens:
        screen.blit(alien.image, (alien.x - 8, alien.y + 8))
    
    screen.blit(player_image, (player_x + 8, player_y))
    player_bullets.draw(screen)
    Alien_bullets.draw(screen)
    barriers.draw(screen)
    
    # display player health
    lives_text = font.render(f"Lives: {player_lives}", True, (255, 255, 255))
    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    Wave_text = font.render(f"Current Waves {Current_Wave}",True, (255, 255, 255))
    #player score
    screen.blit(lives_text, (10, 10))
    screen.blit(score_text, (650, 10))
    screen.blit(Wave_text, (300, 10 ))

    pygame.display.update()

pygame.quit()