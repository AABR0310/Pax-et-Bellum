import random

class Nodes:
    def __init__(self,id,name,population,conn,grain):
        self.id = id
        self.name = name
        self.pop = population
        self.conn = conn
        self.grain = grain


    def grain_prod(self):
        prodRate = random.randint(4,12) * (self.pop//25)
        self.grain += prodRate

    def pop_growth(self):
        oldPop = self.pop
        popRate = random.random()
        popRate /= 12
        popRate += 1
        self.pop *= popRate
        self.pop //= 1
        popDiff = self.pop - oldPop
        self.grain -= popDiff * 5
        if self.grain <= 0:
            self.pop -= popDiff * 4

    def display_info(self):
        print(f"{self.name} population = {self.pop}, grain = {self.grain}")

    
def node_init():
    world = {}
    world["rome"] = Nodes(1,"Rome",5000,["Capau","Brundisium"],100)
    world["capau"] = Nodes(2,"Capau", 2500,["Rome","Neapolis","Tarentum"],100)
    world["tarentum"] = Nodes(3,"Tarentum",2000,["Capau","Brundisium","Syracuse"],100)
    world["syracuse"] = Nodes(4,"Syracuse",2500,["Tarentum","Neapolis"],100)
    world["neapolis"] = Nodes(5,"Neapolis",1500,["Capau","Syracuse"],100)
    world["brundisium"] = Nodes(6,"Brundisium",1000,["Rome","Tarentum"],100)

    return world
