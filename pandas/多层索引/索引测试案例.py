import pandas as pd

df = pd.read_excel('team.xlsx')
print(df)
gr = df.groupby('team')['Q1'].sum()
gr_2 = gr.reset_index()
gr_3 = gr.reset_index(name='sm')
print(gr)
print(gr_2)
print(gr_3)
