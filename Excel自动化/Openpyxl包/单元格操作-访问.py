from openpyxl import Workbook, load_workbook
import pandas as pd

# 创建Excel对象
wb = Workbook()
# 创建当前激活的sheet表对象
ws = wb.active

# 第一种方法: 不推荐,数量量很大时无法确定
ws['A1'] = '这是A1单元格的内容'
ws['A6'] = '正念'

# 方法二: 实例化方法

# 创建一个单元格对象

cell = ws.cell(5, 1, '致良知')  # 第一个参数为所在的行,第二个参数为所在的列,第三个参数表示为要填写的 内容,如果第三个参数不填写就表示为只是获得此单元格对象

print(cell.value)
# 示例,不填写单元格值,将第五行,第B列的值改为
cell2 = ws.cell(5, 2)
cell2.value = '王阳明'

# 关于cell的一些属性\

print(cell.value)  # 获取值: 致良知
print(cell.coordinate)  # 获取坐标 :A5
print(cell.row)  # 获取行号 :5
print(cell.column)  # 获取列   : 1
# print(cell.col_idx)     # 获取列索引 :1
print(cell.column_letter)  # 获取列的字母名称 :A

# 案例演示,写入一个九九乘法表

for i in range(1, 10):
    for j in range(1, 10):
        if i >= j:
            rs = f"{i}*{j}={i * j}"
            cell = ws.cell(i, j)
            cell.value = rs

# 遍历列,大小写无所谓
print(ws['A:c'])
# 遍历行
print(ws[1:5])
# 遍历区域
print(ws['A2:C5'])
# 遍历单行
print(ws[1])
# 遍历单列
print(ws['a'])

# 遍历指定的单元格并且获取单元格内容

for cells in ws['A1:I9']:
    for cell in cells:
        print(cell.value)

print(ws.iter_rows(1,3,2,5)) #读取1-3行,2-5列这个区域 等价于: ws[B1:E5]
5

# wb.save('单元格练习.xlsx')
