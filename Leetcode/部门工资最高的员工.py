"""
https://leetcode.cn/problems/department-highest-salary/?envType=study-plan-v2&envId=30-days-of-pandas&lang=pythondata
"""
import pandas as pd

# 创建 Employee 表
employee_data = {'id': [1, 2, 3, 4, 5],
                 'name': ['Joe', 'Jim', 'Henry', 'Sam', 'Max'],
                 'salary': [70000, 90000, 80000, 60000, 90000],
                 'departmentId': [1, 1, 2, 2, 1]}

employee= pd.DataFrame(employee_data)

# 创建 Department 表
department_data = {'id': [1, 2],
                   'name': ['IT', 'Sales']}

department = pd.DataFrame(department_data)

# 打印 Employee 表
print("Employee 表:")
print(employee)

# 打印 Department 表
print("\nDepartment 表:")
print(department)

# 求取部门最该薪资的员工信息
"""
输出：
+------------+----------+--------+
| Department | Employee | Salary |
+------------+----------+--------+
| IT         | Jim      | 90000  |
| Sales      | Henry    | 80000  |
| IT         | Max      | 90000  |
+------------+----------+--------+
"""

# 合并 Employee 和 Department 数据框，根据 'departmentId' 和 'id' 列进行合并
df = pd.merge(employee, department, how='left', left_on='departmentId', right_on='id', suffixes=('_x', '_y'))
print(df)
# 重命名列名以匹配预期的输出
df.rename(columns={'name_y': 'Department', 'name_x': 'Employee','salary':'Salary'}, inplace=True)
print(df)
# 按 'Department' 列分组，找出每个部门中工资最高的员工
grouped = df.groupby(['Department'])['Salary'].max().reset_index()

# 将结果与原始数据框合并，以获取每个部门中工资最高的员工和工资
result_df = pd.merge(grouped, df, on=['Department', 'Salary'])[['Department', 'Employee', 'Salary']]

print(result_df)

#方法二:
# 接下来，我们根据 Department 列对 df 进行分组，并对 Salary 列应用 transform('max') 函数，
# 这将为每个部门计算最高薪水，并返回一个与原 DataFrame 长度相同的 Series，
# 其中每个值都是对应部门的最高薪水（它不一定是对应员工的薪水）


max_salary = df.groupby('Department')['Salary'].transform('max')
df = df[df['Salary'] == max_salary]

result_df = df[['Department', 'Employee', 'Salary']]

