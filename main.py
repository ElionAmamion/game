import pygame

pygame.init()
display = pygame.display.set_mode((1280, 720))

FPS = pygame.time.Clock()

running = True
while running:
    # event handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # set FPS
    FPS.tick(60)

pygame.quit()
