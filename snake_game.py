import pygame
import random

pygame.init()

screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("My Snake Game")

clock = pygame.time.Clock()
font = pygame.font.Font(None, 40)

snake = [(300, 200), (280, 200), (260, 200)]
direction = "RIGHT"

food = (
    random.randrange(0, 600, 20),
    random.randrange(0, 400, 20)
)

score = 0
game_over = False
running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if not game_over:
                if event.key == pygame.K_LEFT and direction != "RIGHT":
                    direction = "LEFT"
                if event.key == pygame.K_RIGHT and direction != "LEFT":
                    direction = "RIGHT"
                if event.key == pygame.K_UP and direction != "DOWN":
                    direction = "UP"
                if event.key == pygame.K_DOWN and direction != "UP":
                    direction = "DOWN"

            if game_over and event.key == pygame.K_r:
                snake = [(300, 200), (280, 200), (260, 200)]
                direction = "RIGHT"
                food = (
                    random.randrange(0, 600, 20),
                    random.randrange(0, 400, 20)
                )
                score = 0
                game_over = False

    if not game_over:

        head_x, head_y = snake[0]

        if direction == "LEFT":
            head_x -= 20
        if direction == "RIGHT":
            head_x += 20
        if direction == "UP":
            head_y -= 20
        if direction == "DOWN":
            head_y += 20

        new_head = (head_x, head_y)
        snake.insert(0, new_head)

        # Food
        if snake[0] == food:
            score += 1
            food = (
                random.randrange(0, 600, 20),
                random.randrange(0, 400, 20)
            )
        else:
            snake.pop()

        # Wall collision
        if (
            head_x < 0 or
            head_x >= 600 or
            head_y < 0 or
            head_y >= 400
        ):
            game_over = True

        # Body collision
        if new_head in snake[1:]:
            game_over = True

    # Background
    screen.fill((25, 25, 25))

    # Snake
    for part in snake:
        pygame.draw.rect(
            screen,
            (0, 255, 0),
            (part[0], part[1], 20, 20)
        )

    # Food
    pygame.draw.rect(
        screen,
        (255, 0, 0),
        (food[0], food[1], 20, 20)
    )

    # Score
    score_text = font.render(
        f"Score: {score}",
        True,
        (255, 255, 255)
    )
    screen.blit(score_text, (10, 10))

    # Game Over
    if game_over:
        text = font.render("GAME OVER - Press R", True, (255, 255, 255))
        screen.blit(text, (150, 180))

    pygame.display.flip()
    clock.tick(5)

pygame.quit()

screen.fill((25, 25, 25))