import pygame
pygame.init()
screen = pygame.display.set_mode((600,400))
pygame.display.set_caption("Snake Game")
snake_x=10
snake_y=100
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill((0,0,255))
    pygame.draw.rect(screen,(0,200,0),(snake_x,snake_y,20,20))
    pygame.display.update()
pygame.quit()