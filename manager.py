import time
day = 0
def frUpdate():
    time.sleep(0.016)
    #print("frame update")

def simUpdate(day):
    if day % 1 == 0:
        print("daily update")
    if day % 7 == 0:
        print("Weekly update")
    if day % 30 == 0:
        print("monthly update")

def timeTrack(day,varTime):
    if time.time() >= varTime:
        day += 1
        varTime += 2.0
        print(f"day {day}")
        nday = True
        return(day,varTime,nday)
    else:
        nday = False
        return(day,varTime,nday)