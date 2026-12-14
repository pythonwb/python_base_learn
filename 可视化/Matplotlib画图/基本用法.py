"""

`matplotlib.pyplot` 是 Matplotlib 库中一个 面向命令式绘图的子模块，提供了类似 MATLAB 的绘图接口。它的核心作用是 简化图表创建流程，通过维护当前图形和坐标轴的上下文状态，让用户通过简洁的函数调用快速生成可视化结果。

---

**一、核心功能**
**1. 图表创建与绘制**
| 函数              | 作用                           | 示例代码                          |
|-------------------|--------------------------------|----------------------------------|
| `plt.plot()`      | 绘制折线图/曲线图              | `plt.plot(x, y, color='red')`    |
| `plt.scatter()`   | 绘制散点图                     | `plt.scatter(x, y, s=50)`        |
| `plt.bar()`       | 绘制柱状图                     | `plt.bar(categories, values)`   |
| `plt.hist()`      | 绘制直方图                     | `plt.hist(data, bins=20)`        |
| `plt.pie()`       | 绘制饼图                       | `plt.pie(sizes, labels=labels)` |

**2. 图表元素控制**
| 函数                | 作用                         |
|---------------------|------------------------------|
| `plt.title()`       | 设置图表标题                 |
| `plt.xlabel()`      | 设置X轴标签                  |
| `plt.ylabel()`      | 设置Y轴标签                  |
| `plt.legend()`      | 显示图例                     |
| `plt.grid()`        | 添加网格线                   |
| `plt.xlim()`        | 设置X轴范围                 |
| `plt.ylim()`        | 设置Y轴范围                 |

**3. 图形与坐标轴管理**
| 函数               | 作用                          |
|--------------------|-------------------------------|
| `plt.figure()`     | 创建新图形（设置大小、DPI等） |
| `plt.subplot()`    | 创建子图                      |
| `plt.subplots()`   | 批量创建子图（返回axes对象）  |
| `plt.clf()`        | 清除当前图形                  |
| `plt.close()`      | 关闭指定图形窗口              |

---

**二、设计特点**
**1. 状态机模式 (Stateful Interface)**
• 自动跟踪上下文：记录当前激活的图形 (`gcf()`) 和坐标轴 (`gca()`)

• 隐式创建对象：调用 `plt.plot()` 时若不存在坐标轴，自动创建 Figure 和 Axes

• 代码简洁性：适合快速绘图，无需显式管理对象


**2. 与面向对象 API 的兼容**
```python
# 显式面向对象写法 vs 隐式pyplot写法
fig, ax = plt.subplots()       # 显式创建对象
ax.plot(x, y)                  # 操作具体坐标轴

plt.plot(x, y)                 # 隐式使用当前坐标轴
```

---

**三、典型使用场景**
**1. 快速探索性分析**
```python
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 2*np.pi, 100)
y = np.sin(x)

plt.plot(x, y, label='sin(x)')
plt.title("正弦曲线")
plt.xlabel("X轴")
plt.legend()
plt.show()
```

**2. 多子图布局**
```python
plt.subplot(2,1,1)    # 2行1列的第1个子图
plt.plot(x, np.sin(x))

plt.subplot(2,1,2)    # 第2个子图
plt.plot(x, np.cos(x))
plt.tight_layout()    # 自动调整间距
```

**3. 样式定制**
```python
plt.style.use('ggplot')  # 应用预定义样式
plt.plot(x, y,
         linestyle='--',
         marker='o',
         linewidth=2)
plt.savefig('output.png', dpi=300)  # 保存高清图像
```

---

**四、优缺点对比**
| 优点                      | 缺点                          |
|--------------------------|-------------------------------|
| 语法简洁，上手快          | 全局状态可能导致意外行为       |
| 适合简单/快速可视化       | 复杂图表代码可读性较差         |
| 内置丰富样式和预设         | 多线程环境下可能不稳定         |
| 与NumPy无缝集成           | 动画支持较弱                   |

---

**五、最佳实践**
1. 简单图表：直接使用 `plt` 函数链式调用
2. 复杂项目：结合面向对象 API (通过 `plt.subplots()` 获取 `fig` 和 `ax`)
3. 状态管理：
   ```python
   plt.close('all')  # 清除所有图形
   plt.clf()         # 清除当前图形
   plt.cla()         # 清除当前坐标轴
   ```
4. 性能优化：
   • 大数据集使用 `plt.plot(x, y, ',')`（像素点模式）

   • 避免在循环中重复创建图形


---

`matplotlib.pyplot` 通过其状态机设计，成为数据科学家快速可视化的首选工具，但在开发复杂可视化应用时，建议结合面向对象 API 使用以获得更精细的控制。

"""