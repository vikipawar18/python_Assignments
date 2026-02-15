
# ** Create a figure object and put two axes on it, ax1 and ax2. 
#Located at [0,0,1,1] and [0.2,0.5,.2,.2] respectively.**

import numpy as np

import matplotlib.pyplot as plt

# x = np.arange(0 , 100)

# y = x*2

# z = x**2

fig = plt.figure()

ax1 = fig.add_axes([0,0,1,1])

ax2 = fig.add_axes([0.2,0.5,.2,.2])

x =[1, 2, 3, 4, 5, 6, 7 , 8, 9]

y =[1, 2, 3, 4, 5, 6, 7 , 8, 9]

ax1.plot(x , y)

ax2.plot(x , y)



