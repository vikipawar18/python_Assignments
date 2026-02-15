# Follow the instructions to recreate the plots using this data:
#import numpy as np
#x = np.arange(0,100)
#y = x*2
#z = x**2
#Exercise 1
#** Follow along with these steps: **
# ** Create a figure object called fig using plt.figure() **
# ** Use add_axes to add an axis to the figure canvas at [0,0,1,1]. Call this new axis ax. **
# ** Plot (x,y) on that axes and set the labels and titles to match the plot below:**
#** Now plot (x,y) on both axes. And call your figure object to show it.**      

import numpy as np

import pandas as pd

import matplotlib.pyplot as plt

import seaborn as sns


x = np.arange(0 , 100)

y = x*2

z = x**2

fig = plt.figure()

ax = fig.add_axes([0 , 0 , 1 , 1])

x = [1 , 2, 3 , 4 , 5 , 6, 7, 8 , 9]

y = [1 , 2, 3 , 4 , 5 , 6, 7, 8 , 9]

ax.plot( x , y)

ax.set_xlable('x')
ax.set_ylable('y')

ax.show()

