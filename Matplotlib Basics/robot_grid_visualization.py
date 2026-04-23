
import numpy as np
import matplotlib.pyplot as plt


grid = np.zeros((5,5))

# * Here 1 is considered as obstacles and 0 is free space

grid[0][1] = 1
grid[1][2] = 1
grid[2][4] = 1
grid[2][1] = 1
grid[4][1] = 1
grid[1][4] = 1
grid[3][2] = 1
grid[3][3] = 1
grid[3][0] = 1
grid[4][4] = 1

plt.imshow(grid,cmap='gray')
plt.title('Robot Grid Visualization')
plt.colorbar()
plt.show()