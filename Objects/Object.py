import pygame

class Object():
    # initiation method
    def __init__(self) -> None:
        pass

    # define new points
    def point(self, x:int, y:int, z:int):
        coordinate = (x, y, z)
        return coordinate
    
    def draw(self, surface, *points:tuple):
        for point in points:
            pygame.draw.circle(surface, (255, 255, 255), point, 5)
