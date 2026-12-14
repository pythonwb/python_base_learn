import pulp

# 创建线性规划问题
prob = pulp.LpProblem("Maximize Profit", pulp.LpMaximize)

# 定义变量
x = pulp.LpVariable("x", lowBound=0, upBound=400, cat='Integer')
y = pulp.LpVariable("y", lowBound=0, upBound=300, cat='Integer')

# 定义约束条件
prob += x <= 400
prob += y <= 300
prob += x <= 500
prob += y <= 400
prob += x <= 500 - y
prob += y <= 400 - x

# 定义目标函数
prob += 5*x + 4*y

# 求解问题
prob.solve()

# 输出结果
print("最大利润为: ", pulp.value(prob.objective))
print("最佳的橡皮鸭数量为: ", pulp.value(x))
print("最佳的橡皮鱼数量为: ", pulp.value(y))
