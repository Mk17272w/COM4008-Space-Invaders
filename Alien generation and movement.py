import pygame
import random

pygame.init() 

#Screen 
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Space invader")

screen_width = screen.get_width()
screen_height = screen.get_height()

#Alien variables
Alien_Width = 25
Alien_Height = 15
Alien_pos_X = 45
Alien_pos_Y = 15

Current_Wave = 1
Max_Waves = 3

Alien_speed = 5
Alien_direction = 1
clock = pygame.time.Clock()

Alien_types = [ # List dictionary for alien types 
    {
        "Colour": (0, 255, 0),
        "Health": 1,
        "Speed": 1,
        "Points": 5 
    },
    {
        "Colour": (255, 55, 0),
        "Health": 1,
        "Speed": 1,
        "Points": 10
    },
    {
        "Colour": (255, 155, 0),
        "Health": 1,
        "Speed": 1,
        "Points": 15 
    },
]

class Alien:
    def __init__(self, x, y, Alien_type):
        self.x = x 
        self.y = y
        self.width = 25
        self.height = 25

        self.alive = True

        self.colour = Alien_type["Colour"]
        self.health = Alien_type["Health"]
        self.speed = Alien_type["Speed"]
        self.point = Alien_type["Points"]

def create_wave(wave_number): # wave creation for aliens 
    Aliens_list = []

    rows = 2 + wave_number
    cols = 5

    for row in range(rows):
        for col in range(cols): # spawns aliens on row number
            Alien_type = Alien_types[ # stops having more rows than alien types
                min(row, len(Alien_types)-1)
            ]

            New_Alien = Alien(
                100 + col * 80,
                50 + row * 60,
                Alien_type
            )
         

            Aliens_list.append(New_Alien)
    return Aliens_list 

Aliens = create_wave(Current_Wave)
Starting_Aliens = len(Aliens)
running = True

while running:
    screen.fill((0, 0, 0))
    clock.tick(60)
    #Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN: # kill command
            if event.key == pygame.K_k:
                for alien in Aliens:
                    Aliens.remove(alien)
                    break

    if not any(alien.alive for alien in Aliens):
        Current_Wave += 1

        if Current_Wave <= Max_Waves: # checks wave 
            Aliens = create_wave(Current_Wave)
            Starting_Aliens = len(Aliens)
            Alien_direction = 1
        else:
            running = False

    move_down= False

    # Increase speed as aliens die
    Alien_speed = 2 + (Starting_Aliens - len(Aliens)) * 0.2
     
    #aliens move
    for alien in Aliens:    
        if alien.alive: # if aliens alive multiply then (speed x direction)
            alien.x += Alien_speed * Alien_direction 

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
                if alien.alive:
                     alien.y += 20

    for alien in Aliens:
        if alien.alive: # check for still alive
            pygame.draw.rect( #draws the aliens
                screen,
                alien.colour,
                (alien.x, alien.y, Alien_Width, Alien_Height)
            )

    pygame.display.update()

pygame.quit()