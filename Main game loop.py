import pygame
pygame.init() 

#Screen 
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Space invader")

#player 
player_lives = 3
player_x = 370
player_y = 500
player_speed = 5


clock = pygame.time.Clock()
bullets = pygame.sprite.Group()

class Projectile(pygame.sprite.Sprite):
    def __init__(self, x, y, speed, direction, colour):
        super().__init__()

        self.image = pygame.Surface((5, 15))
        self.image.fill(colour)

        self.rect = self.image.get_rect(center=(x, y))
        self.speed = speed
        self.direction = direction

    def update(self):
        self.rect.y += self.speed * self.direction

        if self.rect.bottom < 0 or self.rect.top > 600:
            self.kill()

# White player bullet
bullets.add(Projectile(400, 500, 7, -1, (255, 255, 255)))

# Red alien bullet
bullets.add(Projectile(300, 100, 5, 1, (255, 0, 0)))

running = True
while running:
    # 1. Handle Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # check for player Input
    keys = pygame.key.get_pressed()

   # Left controls 
    if keys[pygame.K_a] or keys[pygame.K_LEFT]:
          player_x -= player_speed
  
    # Right controls 
    if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
          player_x += player_speed
    

    # Update Game 
    bullets.update()
    #player update will go here 
    #alien update will go here 
    
    #Check Collisions
   

    #  the Win/Lose Conditions
    # if aliens = 0 (start next wave)
   
   #ending game once player has no lives left 
    if player_lives <= 0:
        running = False 

    # Draws everything
    screen.fill((0, 0, 0))
    bullets.draw(screen)
    pygame.draw.rect(screen, (255, 255, 255,), (player_x, player_y, 64,64))


    pygame.display.update()




    # 7. Control FPS
    clock.tick(60)

pygame.quit()