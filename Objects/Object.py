import pygame
import math

class Object():
    # initiation method
    def __init__(self) -> None:
        pass

    # define new points
    def point(self, x:int, y:int, z:int) -> list:
        coordinate = [x, y, z]
        return coordinate
    
    # draw a point
    def draw(self, surface:pygame.Surface, point:list) -> list:
        pygame.draw.circle(surface, (255, 255, 0), (point[0], point[1]), 5)
        coordinate2D = [point[0], point[1]]
        return coordinate2D

    # draw line between two points
    def connectAB(self, surface:pygame.Surface, pointA:list, pointB:list):
        pygame.draw.line(surface, (255, 255, 255), (pointA[0], pointA[1]), (pointB[0], pointB[1]), 1)

    # rotate on specified axis
    def rotateX(self, rotation:float, point:list, rotationCenter:list=[0, 0, 0]):
        rotation = math.radians(rotation)
        x, y, z = rotationCenter

        tempPoint = point.copy()

        point[1] -= y
        point[2] -= z

        point[1] = (math.cos(rotation)*tempPoint[1])+((math.sin(rotation)*-1)*tempPoint[2])
        point[2] = (math.sin(rotation)*tempPoint[1])+(math.cos(rotation)*tempPoint[2])

        point[1] += y
        point[2] += z
        return point
    
    def rotateY(self, rotation:float, point:list, rotationCenter:list=[0, 0, 0]):
        rotation = math.radians(rotation)
        x, y, z = rotationCenter

        tempPoint = point.copy()

        point[0] -= x
        point[2] -= z

        point[0] = (math.cos(rotation)*tempPoint[0])+((math.sin(rotation))*point[2])
        point[2] = ((math.sin(rotation)*-1)*tempPoint[0])+(math.cos(rotation)*point[2])

        point[0] += x
        point[2] += z
        return point
    def rotateZ(self, rotation:float, point:list, rotationCenter:list=[0, 0, 0]):
        rotation = math.radians(rotation)
        x, y, z = rotationCenter

        tempPoint = point.copy()

        point[0] -= x
        point[1] -= y

        point[0] = (math.cos(rotation)*tempPoint[0])+((math.sin(rotation)*-1)*tempPoint[1])
        point[1] = (math.sin(rotation)*tempPoint[0])+(math.cos(rotation)*tempPoint[1])

        point[0] += x
        point[1] += y
        return point
