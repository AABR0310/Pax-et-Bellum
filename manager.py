import time
from nodes import *
day = 0
def frUpdate():
    time.sleep(0.016)
    #print("frame update")

def simUpdate(day,world):
    if day % 1 == 0:
        print(f"day {day}")
    if day % 7 == 0:
        for x in world.values():
            x.grain_prod()
            x.pop_growth()
        print("weekly update")
    if day % 30 == 0:
        for x in world.values():
            x.display_info()
        print("Monthly Update")

def timeTrack(day,varTime):
    if time.time() >= varTime:
        day += 1
        varTime += 1.0
        nday = True
        return(day,varTime,nday)
    else:
        nday = False
        return(day,varTime,nday)