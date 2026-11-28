import pygame
pygame.init()
screen = pygame.display.set_mode((800,600))
pygame.display.set_caption("Snake-Game")
snake_x=100
snake_y=100
direction = "RIGHT"
clock = pygame.time.Clock()
running = True
while running :
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RIGHT:
                direction = "RIGHT"
            if event.key == pygame.K_LEFT :
                direction = "LEFT"
            if event.key == pygame.K_UP:
                direction = "UP"
            if event.key == pygame.K_DOWN :
                direction = "DOWN"
    if direction == "RIGHT":
        snake_x+=10
    if direction == "LEFT":
        snake_x-=10
    if direction == "UP":
        snake_y-=10
    if direction == "DOWN":
        snake_y+=10
    screen.fill((0,0,225))
    pygame.draw.rect(screen,(0,255,0),(snake_x,snake_y,20,20))
    pygame.display.update()
    clock.tick(20)
pygame.quit()