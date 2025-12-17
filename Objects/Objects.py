def cube(origin:list, distanceAB:int, fixpoint:int) -> list:
    for i in range(2):
        if origin[i]%1 < 0.5:
            origin[i] = int(origin[i])
        else:
            origin[i] = int(origin[i]+1)

    if fixpoint == 0:
        points = [[origin[0], origin[1], origin[2]], [origin[0], origin[1], origin[2]+distanceAB], [origin[0], origin[1], origin[2]], [origin[0], origin[1]+distanceAB, origin[2]], [origin[0], origin[1], origin[2]],
                  [origin[0]+distanceAB, origin[1], origin[2]], [origin[0]+distanceAB, origin[1], origin[2]+distanceAB], [origin[0]+distanceAB, origin[1], origin[2]],
                  [origin[0]+distanceAB, origin[1]+distanceAB, origin[2]], [origin[0]+distanceAB, origin[1]+distanceAB, origin[2]+distanceAB], [origin[0]+distanceAB, origin[1]+distanceAB, origin[2]],
                  [origin[0], origin[1]+distanceAB, origin[2]], [origin[0], origin[1]+distanceAB, origin[2]+distanceAB], [origin[0], origin[1], origin[2]+distanceAB],
                  [origin[0], origin[1]+distanceAB, origin[2]+distanceAB], [origin[0]+distanceAB, origin[1]+distanceAB, origin[2]+distanceAB], [origin[0]+distanceAB, origin[1], origin[2]+distanceAB], [origin[0], origin[1], origin[2]+distanceAB], [origin[0], origin[1]+distanceAB, origin[2]+distanceAB]]

    if fixpoint == 8:
        if distanceAB%2 != 0:
            distanceAB += 1
        points = [[origin[0]-distanceAB/2, origin[1]-distanceAB/2, origin[2]-distanceAB/2], [origin[0]-distanceAB/2, origin[1]-distanceAB/2, origin[2]+distanceAB/2], [origin[0]-distanceAB/2, origin[1]-distanceAB/2, origin[2]-distanceAB/2],
                  [origin[0]+distanceAB/2, origin[1]-distanceAB/2, origin[2]-distanceAB/2], [origin[0]+distanceAB/2, origin[1]-distanceAB/2, origin[2]+distanceAB/2], [origin[0]+distanceAB/2, origin[1]-distanceAB/2, origin[2]-distanceAB/2],
                  [origin[0]+distanceAB/2, origin[1]+distanceAB/2, origin[2]-distanceAB/2], [origin[0]+distanceAB/2, origin[1]+distanceAB/2, origin[2]+distanceAB/2], [origin[0]+distanceAB/2, origin[1]+distanceAB/2, origin[2]-distanceAB/2],
                  [origin[0]-distanceAB/2, origin[1]+distanceAB/2, origin[2]-distanceAB/2], [origin[0]-distanceAB/2, origin[1]-distanceAB/2, origin[2]-distanceAB/2], [origin[0]-distanceAB/2, origin[1]+distanceAB/2, origin[2]-distanceAB/2],
                  [origin[0]-distanceAB/2, origin[1]+distanceAB/2, origin[2]-distanceAB/2], [origin[0]-distanceAB/2, origin[1]-distanceAB/2, origin[2]-distanceAB/2], [origin[0]-distanceAB/2, origin[1]+distanceAB/2, origin[2]-distanceAB/2], [origin[0]-distanceAB/2, origin[1]+distanceAB/2, origin[2]+distanceAB/2],
                  [origin[0]+distanceAB/2, origin[1]+distanceAB/2, origin[2]+distanceAB/2], [origin[0]+distanceAB/2, origin[1]-distanceAB/2, origin[2]+distanceAB/2], [origin[0]-distanceAB/2, origin[1]-distanceAB/2, origin[2]+distanceAB/2], [origin[0]-distanceAB/2, origin[1]+distanceAB/2, origin[2]+distanceAB/2]]
    return points
