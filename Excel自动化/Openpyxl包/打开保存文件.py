from openpyxl import Workbook, load_workbook

# wb = Workbook()  # 实例化对象,新建一个文件

wb = load_workbook(r"C:\Users\USER\OneDrive\py_learn\pythonProject1\Excel自动化\Openpyxl包\open测试.xlsx")
ws = wb.active  # 获取当前激活的sheet表
print(ws.title)  # 获取当前激活的sheet表的标题

# wb.save(r'C:\Users\USER\OneDrive\py_learn\pythonProject1\Excel自动化\Openpyxl包\新建文件测试.xlsx')  # 保存地址
