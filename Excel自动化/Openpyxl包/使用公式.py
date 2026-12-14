from openpyxl import Workbook, load_workbook
from openpyxl.utils import FORMULAE
from openpyxl.formula.translate import Translator

# print(len(FORMULAE))


wb = Workbook()

ws = wb.active

ws.append(['成本', '价格', '销量', '销售额', '成本额'])
ws.append([1, 6, 10])
ws.append([3, 9, 5])
ws.append([2, 6, 10])
ws.append([2, 4, 10])

# 求出销售额 ,使用公式的时候要加上"="符号

# 方法一:使用 Translator()类实现
ws["D2"] = "=B2*C2"
ws['D3'] = Translator(formula="=B2*C2", origin='D2').translate_formula('D3')
ws['D4'] = Translator(formula="=B2*C2", origin='D2').translate_formula('D4')
ws['D5'] = Translator(formula="=B2*C2", origin='D2').translate_formula('D5')

# 方法一:for循环遍历单元格
# ws["D2"]="=B2*C2"
# for i in range(2,6):
#     cell = ws.cell(i,4)
#     cell.value=f"=B{i}*C{i}"


# 求出销售和成本额

for cell in ws['D2:E5']:
    # print(cell) 元组对象
    # print(cell[0])
    cell[0].value = Translator(formula="=B2*C2", origin="D2").translate_formula(cell[0].coordinate)
    cell[1].value = Translator(formula="=A2*C2", origin="E2").translate_formula(cell[1].coordinate)

wb.save('公式.xlsx')
