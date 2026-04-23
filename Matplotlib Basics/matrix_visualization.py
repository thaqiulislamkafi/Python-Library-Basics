
import numpy as np
import matplotlib.pyplot as plt

a = np.array([[1,2,3],
             [4,5,6],
             [7,8,9]
             ])

# * imshow func used to convert matrix to visual display
plt.imshow(a,cmap='cool')
plt.colorbar()
plt.title('Matrix Visualization')
plt.show()

