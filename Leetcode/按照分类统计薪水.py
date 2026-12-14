"""
+-------------+------+
| 列名        | 类型  |
+-------------+------+
| account_id  | int  |
| income      | int  |
+-------------+------+
在 SQL 中，account_id 是这个表的主键。
每一行都包含一个银行帐户的月收入的信息。


查询每个工资类别的银行账户数量。 工资类别如下：

"Low Salary"：所有工资 严格低于 20000 美元。
"Average Salary"： 包含 范围内的所有工资 [$20000, $50000] 。
"High Salary"：所有工资 严格大于 50000 美元。

结果表 必须 包含所有三个类别。 如果某个类别中没有帐户，则报告 0 。

按 任意顺序 返回结果表。

查询结果格式如下示例。



示例 1：

输入：
Accounts 表:
+------------+--------+
| account_id | income |
+------------+--------+
| 3          | 108939 |
| 2          | 12747  |
| 8          | 87709  |
| 6          | 91796  |
+------------+--------+
输出：
+----------------+----------------+
| category       | accounts_count |
+----------------+----------------+
| Low Salary     | 1              |
| Average Salary | 0              |
| High Salary    | 3              |
+----------------+----------------+
"""
import pandas as pd
accounts= pd.DataFrame({'account_id':[3,2,8,6],'income':[108939,12747,87709,91796]})
# accounts.set_index('account_id', inplace=True)
print(accounts)


def j_salary(x):
    if x < 20000:
        return "Low Salary"
    elif 20000 <= x <= 50000:
        return "Average Salary"
    elif 50000 < x:
        return "Hight Salary"


accounts['category'] = accounts.income.apply(j_salary)
#按照类别分组计数,为空的组为0
counts = accounts.groupby('category').size().reset_index(name='accounts_count')
print(counts)
print(type(counts))
