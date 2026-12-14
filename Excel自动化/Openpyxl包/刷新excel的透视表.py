import win32com.client


def refresh_pivot_table(file_path, sheet_name, pivot_table_name):
    """
    title: 刷新Excel数据透视表
    description: 刷新指定Excel文件中的数据透视表
    inputs:
        - file_path (file): Excel文件的路径，eg: "path/to/file.xlsx"
        - sheet_name (str): 表格的名称，eg: "Sheet1"
        - pivot_table_name (str): 数据透视表的名称，eg: "PivotTable1"
    outputs:
        - None
    """
    excel = win32com.client.Dispatch("Excel.Application")
    excel.Visible = False
    workbook = excel.Workbooks.Open(file_path)
    sheet = workbook.Sheets(sheet_name)

    # 查找数据透视表对象
    pivot_table = None
    for pt in sheet.PivotTables():
        if pt.Name == pivot_table_name:
            pivot_table = pt
            break

    if pivot_table is not None:
        pivot_table.RefreshTable()
        workbook.Save()
        workbook.Close()
        excel.Quit()
    else:
        print(f"未找到名称为'{pivot_table_name}'的数据透视表。")



refresh_pivot_table(r"C:\Users\USER\Downloads\ODS_小红书_分日总消耗.xlsx",'Sheet1','数据透视表1')