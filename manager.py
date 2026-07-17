import time
day = 0
def frUpdate():
    time.sleep(0.016)
    print("frame update")

def timeTrack(day,varTime):
    if time.time() >= varTime:
        day += 1
        varTime += 2.0
        print(f"day {day}")
        return(day,varTime)
    else:
        return(day,varTime)