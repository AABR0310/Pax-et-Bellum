from manager import *
from nodes import *
world = node_init()
day = 0
varTime = time.time() + 2.0
def gameLoop(day,varTime,world):
    while True:
        frUpdate()
        day,varTime,nday = timeTrack(day,varTime)
        if nday == True:
            simUpdate(day,world)

gameLoop(day,varTime,world)