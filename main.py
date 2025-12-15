from Objects.Object import Object
from ENUMS import FIXPOINT
import Objects.Objects
import pygame

pygame.init()
display = pygame.display.set_mode((1280, 720))

TIME = pygame.time.Clock()
OBJECT = Object()

origin = OBJECT.point(640, 360, 180)

running = True
while running:
    # event handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # draw points
    cube = Objects.Objects.cube(origin, 90, FIXPOINT.LeftTopFront)
    for point in cube:
        OBJECT.draw(display, point)
    for point in range(len(cube)-1):
        OBJECT.connectAB(display, cube[point], cube[point+1])

    # rotate object
    # must not be origin, each point should be transformed!!!
    cube = OBJECT.rotateX(0.003, origin)

    # update whole screen
    pygame.display.flip()
    display.fill((0, 0, 0))

    # set FPS
    TIME.tick(60)

pygame.quit()
