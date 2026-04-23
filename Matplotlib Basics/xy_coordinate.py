
import matplotlib.pyplot as plt

x = [1,2,3,4,5,6]
y = [2,3,4,5,6,7]

plt.scatter(x,y,s=100,c='yellow',marker='o',alpha=0.7)
plt.title('Simple Scatter Plot')
plt.xlabel("X-Axis")
plt.ylabel("Y-Axis")
plt.show()