import pygame

pygame.init()

screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("TEST GAME")

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((255, 255, 255))

    pygame.draw.rect(screen, (255, 0, 0), (250, 150, 100, 100))

    pygame.display.flip()

pygame.quit()