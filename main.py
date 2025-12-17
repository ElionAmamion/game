from Objects.Object import Object
from ENUMS import FIXPOINT
import Objects.Objects
import pygame
import copy

pygame.init()
display = pygame.display.set_mode((1280, 720), pygame.RESIZABLE|pygame.SCALED)

TIME = pygame.time.Clock()
OBJECT = Object()

origin = OBJECT.point(100, 100, 100)
cube = Objects.Objects.cube(origin, 90, FIXPOINT.center)
originalCube = copy.deepcopy(cube)  # Store original coordinates

running = True
rotation_total = 0
while running:
    # event handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # rotate object from original coordinates
    rotation_total += 3
    cube = copy.deepcopy(originalCube)
    for i, point in enumerate(cube):
        rotatedPoint = copy.deepcopy(point)
        rotatedPoint = OBJECT.rotateX(rotation_total, rotatedPoint, origin)
        rotatedPoint = OBJECT.rotateY(rotation_total, rotatedPoint, origin)
        rotatedPoint = OBJECT.rotateZ(rotation_total, rotatedPoint, origin)
        cube[i] = rotatedPoint

    # draw points
    for point in cube:
        OBJECT.draw(display, point)
    for point in range(len(cube)-1):
        OBJECT.connectAB(display, cube[point], cube[point+1])

    # update whole screen
    pygame.display.flip()
    display.fill((0, 0, 0))

    # set FPS
    TIME.tick(30)

pygame.quit()
