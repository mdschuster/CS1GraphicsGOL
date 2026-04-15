from CS1Graphics import *
from Cell import *
import random

height=800
width=1200

size=10
rows=int(height/size)
cols=int(width/size)
grid = [[None for j in range(cols)] for i in range(rows)]
tempGrid = [[0 for j in range(cols)] for i in range(rows)]

def setup():
    create_canvas(width, height, "GOL")
    set_fps(60)
    for i in range(rows):
        for j in range(cols):
            grid[i][j]=Cell(i,j,size)
            grid[i][j].updateState(random.randint(0, 1))
            if i==0 or j==0 or i==rows-1 or j==cols-1:
                grid[i][j].updateState(0)
            tempGrid[i][j]=grid[i][j].state


def draw():
    for i in range(1,rows-1):
        for j in range(1,cols-1):
            centerState=tempGrid[i][j]
            sum=0
            for u in range(-1, 2): #exclusive for the end of the range, so to go to +1, we need to put 2
                for v in range(-1,2):
                    sum=sum+tempGrid[i+u][j+v]
            sum=sum-tempGrid[i][j]


            if(centerState==1):
                if(sum<2 or sum>3):
                    grid[i][j].updateState(0)
            else:
                if(sum==3):
                    grid[i][j].updateState(1)

    for i in range(rows):
        for j in range(cols):
            tempGrid[i][j] = grid[i][j].state


run()