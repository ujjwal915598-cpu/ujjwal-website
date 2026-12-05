import pygame
import random

pygame.init()

screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Ujjwal Car Game")

car = pygame.Rect(275, 330, 50, 50)

enemy = pygame.Rect(
    random.randint(0, 550),
    -50,
    50,
    50
)

clock = pygame.time.Clock()

running = True
speed = 5

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        car.x -= 5

    if keys[pygame.K_RIGHT]:
        car.x += 5

    if car.x < 0:
        car.x = 0

    if car.x > 550:
        car.x = 550

    enemy.y += speed

    if enemy.y > 400:
        enemy.y = -50
        enemy.x = random.randint(0, 550)

    if car.colliderect(enemy):
        print("Game Over!")
        running = False

    screen.fill((30, 30, 30))

    pygame.draw.rect(screen, (0, 150, 255), car)
    pygame.draw.rect(screen, (255, 50, 50), enemy)

    pygame.display.update()

    clock.tick(60)

pygame.quit()