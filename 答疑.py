import pandas as pd
import numpy as np
hkt = pd.read_excel(r"C:\Users\USER\Documents\WeChat Files\wxid_8o3vqrksurhf21\FileStorage\File\2023-09\test(1).XLSX",
                    sheet_name='sheet1',
                    skipfooter=2,usecols=[3,4,5,6,8,10,11,16],
                    dtype={'客户编号':object})
print(hkt)
# hkt['业务员'].fillna(hkt['区域'],inplace=True)
# hkt[hkt['汇率'] > 1]
# cut = pd.read_excel(
#     r'C:\Users\USER\Desktop\customer.xlsx',
#     usecols=['用友ID','客户ID','客户','县ID','县','市','省','调整否']
# )
# cut0 = cut[cut['调整否'] == 0]
# cut1 = cut[cut['调整否'] == 1]
# # salesmen = pd.read_excel(
# #     r'C:\Users\USER\Desktop\salesmen.xlsx'
# # )