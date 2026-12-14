from openpyxl import Workbook, load_workbook
import pandas as pd

# 创建Excel对象
wb = Workbook()
# 创建当前激活的sheet表对象
ws = wb.active

x = 1
for i in range(1, 11):
    for j in range(1, 11):
        cell = ws.cell(i, j, x)
        x += 1

# 合并单元格
ws.merge_cells("B1:C2")

# 取消合并单元格
ws.unmerge_cells("B1:C2")

# 插入行和列

ws.insert_cols(2,3)     # 从第二列开始插入3列
ws.insert_rows(2,3)     # 从第二行开始插入3行


# 删除行和列
ws.delete_cols(3,3)     # 从第三列开始删除三列

ws.delete_rows(3,4)     # 从第三行开始删除4行

# 移动单元格,move_range()第一个参数:移动的区域,第二个参数:移动的行,第三个参数移动几列 ,正负表示方向,

ws.move_range("B1:C2",2,3)  # 向下移动2行向右移动三列

ws.move_range("D4:F6",-2,-3) # 向上移动2行,向左移动3列



wb.save('操作单元格测试.xlsx')
