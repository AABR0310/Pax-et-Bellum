from manager import *
from nodes import *
world = node_init()
day = 0
varTime = time.time() + 2.0
def gameLoop(day,varTime,world):
    dD = 0
    dM = 1
    dY = -300
    while True:
        frUpdate()
        day,varTime,nday = timeTrack(day,varTime)
        if nday == True:
            simUpdate(day,world)
            dD,dM,dY = toDate(dD,dM,dY)

gameLoop(day,varTime,world)