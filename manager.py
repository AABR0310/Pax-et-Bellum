import time
from nodes import *
day = 0
def frUpdate():
    time.sleep(0.016)
    #print("frame update")

def simUpdate(day,world):
    if day % 1 == 0:
        pass
    if day % 7 == 0:
        for x in world.values():
            x.grain_prod()
            x.pop_growth()
    if day % 30 == 0:
        for x in world.values():
            x.display_info()

def timeTrack(day,varTime):
    if time.time() >= varTime:
        day += 1
        varTime += 0
        nday = True
        return(day,varTime,nday)
    else:
        nday = False
        return(day,varTime,nday)

def toDate(disDay,disMonth,disYear):
    disDay += 1
    if disDay > 30:
        disMonth += 1
        disDay = 1
    if disMonth > 12:
        disYear += 1
        disDay = 1
        disMonth = 1
    if disYear == 0:
        disYear += 1
    if disYear >= 0:
        print(f"{disDay}/{disMonth}/{disYear}AD")
    else:
        y = disYear * -1
        print(f"{disDay}/{disMonth}/{y}BC")
    return disDay,disMonth,disYear