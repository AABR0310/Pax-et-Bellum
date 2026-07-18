from manager import *
day = 0
varTime = time.time() + 2.0
def gameLoop(day,varTime):
    while True:
        frUpdate()
        day,varTime,nday = timeTrack(day,varTime)
        if nday == True:
            simUpdate(day)

gameLoop(day,varTime)