import numpy as np
import matplotlib.pyplot as plt

# 画出sigmod函数在定义域(-10, 10)上的图像

x= np.linspace(-10, 10, 1000)
y = 1/(1+np.exp(-x))

plt.plot(x, y)
plt.show()