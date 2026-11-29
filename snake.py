
import pygame
import random

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Snake Game")

# Snake body
snake_body = [
    [100, 100],
    [80, 100],
    [60, 100]
]

direction = "RIGHT"

# Food position
food_position = [
    random.randrange(0, 600, 20),
    random.randrange(0, 400, 20)
]

clock = pygame.time.Clock()

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_RIGHT and direction != "LEFT":
                direction = "RIGHT"

            elif event.key == pygame.K_LEFT and direction != "RIGHT":
                direction = "LEFT"

            elif event.key == pygame.K_UP and direction != "DOWN":
                direction = "UP"

            elif event.key == pygame.K_DOWN and direction != "UP":
                direction = "DOWN"

    # Current head position
    head_x = snake_body[0][0]
    head_y = snake_body[0][1]

    # Calculate new head position
    if direction == "RIGHT":
        head_x += 20

    elif direction == "LEFT":
        head_x -= 20

    elif direction == "UP":
        head_y -= 20

    elif direction == "DOWN":
        head_y += 20

    new_head = [head_x, head_y]

    # Add new head
    snake_body.insert(0, new_head)

    # Check food collision
    if new_head == food_position:

        # Generate new food
        while True:
            food_position = [
                random.randrange(0, 600, 20),
                random.randrange(0, 400, 20)
            ]

            if food_position not in snake_body:
                break

    else:
        # Remove last segment
        snake_body.pop()

    # Background
    screen.fill((0, 0, 0))

    # Draw snake body
    for segment in snake_body:

        pygame.draw.rect(
            screen,
            (0, 255, 0),
            (segment[0], segment[1], 20, 20)
        )

    # Draw food
    pygame.draw.rect(
        screen,
        (255, 0, 0),
        (food_position[0], food_position[1], 20, 20)
    )

    pygame.display.update()

    clock.tick(15)

pygame.quit()
