from openpyxl import Workbook, load_workbook

wb = load_workbook(r"C:\Users\USER\OneDrive\py_learn\pythonProject1\Excel自动化\Openpyxl包\open测试.xlsx")

ws = wb.active

print(ws.title)  # 获取当前工作表的名称

sheet_names = wb.sheetnames  # 获取所有的工作表名称,返回一个列表
# 获取表的下标位置（下标从0开始）
# index = wb.get_index(ws2)  # 推荐下面的获取方法
index = wb.index(ws)
print("get_index:", index)

print(sheet_names)

# 新的工作表的创建,放在第三个位置
# ws2 = wb.create_sheet('测试创建新的工作表', 3)
# ws3 = wb.create_sheet('测试创建新的工作表', 3)


# 激活sheet 表
ws4 =wb['模拟数据']
print(ws4)
# 移动sheet表,负数表示往左移动,正数表示往右移动
wb.move_sheet('明细数据',-2)
#删除sheet表
del wb['测试创建新的工作表1']
del wb[['测试创建新的工作表2']]
print(sheet_names)
wb.save(r"C:\Users\USER\OneDrive\py_learn\pythonProject1\Excel自动化\Openpyxl包\open测试.xlsx")
# 复制工作表
cp_sheet = wb.copy_worksheet(ws)
print(cp_sheet.title)  # 输出：my_sheet111 Copy
# 工作表信息
print(ws.max_row)  # 最大行数，例如14
print(ws.max_column)  # 最大列数，例如20
print(ws.dimensions)  # 已启用的单元格范围，例如A1:T14
print(ws.encoding)  # 编码类型，例如utf-8
print(ws.sheet_view)  # 对象信息
