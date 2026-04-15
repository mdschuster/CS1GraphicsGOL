from CS1Graphics import *

class Cell:

    def __init__(self,y,x,size):
        # Instance attributes (unique to each instance)
        self.state = 0
        self.x=x
        self.y=y
        self.size=size
        self.graphic = rectangle(x*size,y*size,size,size,WHITE)
        self.graphic.setOutline(BLACK)

    def updateState(self,state):
        self.state=state
        if state==1:
            self.graphic.setFill(BLACK)
        else:
            self.graphic.setFill(WHITE)