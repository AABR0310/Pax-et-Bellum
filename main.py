from manager import *
day = 0
varTime = time.time() + 2.0
def gameLoop(day,varTime):
    while True:
        frUpdate()
        day,varTime = timeTrack(day,varTime)

gameLoop(day,varTime)