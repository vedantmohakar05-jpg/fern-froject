import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt 
import matplotlib.cm as cm 
def func1(x , y ):
    return ( 0.0 , 0.16*y)
def func2(x , y ): 
    return ( 0.85*x + 0.04*y , -0.04*x+0.85*y+1.60)
def func3( x , y ): 
    return (0.2*x -0.26*y , 0.23*x+0.22*y+1.6)
def func4(x, y ): 
    return( -0.15*x+0.26*y , 0.26*x+0.24*y+0.44)
funcs=[ func1 , func2 , func3 , func4]
w , h = 300 , 300
fern_image = np.zeros((w , h ))
points = 100000
x , y = 0 , 0 
for i in range(points):
    func = np.random.choice(funcs , p=[0.01 , 0.85 , 0.07 , 0.07])
    x , y = func( x, y )
    ix , iy = int(w/2+x*w/10 ) , int(y*h/12)
    fern_image[iy, ix] = 1 
plt.imshow(fern_image[::-1, :] , cmap = cm.Greens)
plt.show()
