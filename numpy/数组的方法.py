import numpy as np

t = np.arange(0, 24).reshape(4, 6)
print(t)
print(np.sum(t))
print(np.sum(t, axis=0))  # 按照行累加
print(np.sum(t, axis=1))  # 按照列累加
