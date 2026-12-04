import pygame

pygame.init()

#screen
screen = pygame.display.set_mode((800, 600))
screen_width = screen.get_width()
screen_height = screen.get_height()


pygame.display.set_caption("Boss Test")
font = pygame.font.Font(None, 36)

clock = pygame.time.Clock()


class Boss:
    def __init__(self):
        #boss sprite
        self.Boss_image = pygame.image.load("Boss.png").convert_alpha()
        self.Boss_image = pygame.transform.scale(self.Boss_image, (200, 200))

        # the bosses positions
        self.x = 300
        self.y = 50
        self.width = 120 
        self.height = 60 
        self.speed = 4

    def move(self):
        self.x += self.speed

        if self.x <= 0 or self.x + self.width >= screen.get_width():
            self.speed *= -1 

    #draws the boss
    def draw(self, screen):
        screen.blit(self.Boss_image, (self.x, self.y))

boss =  Boss()
Clock = pygame.time.Clock()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    #boss calls
    boss.move()
   
    screen.fill((0, 0, 0))
    boss.draw(screen)
   

    pygame.display.update()
    clock.tick(60)


pygame.quit()