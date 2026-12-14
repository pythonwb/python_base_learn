
from nicegui import ui
from random import random

chart = ui.highchart({
    'title': False,
    'chart': {'type': 'bar'},
    'xAxis': {'categories': ['A', 'B']},
    'series': [
        {'name': 'Alpha', 'data': [0.1, 0.2]},
        {'name': 'Beta', 'data': [0.3, 0.4]},
    ],
}).classes('w-full h-64')

def update():
    chart.options['series'][0]['data'][0] = random()
    chart.update()

ui.button('Update', on_click=update)



company_names = []
stock_prices = []

company_input = ui.input('公司名称')
price_input = ui.input('股票价格')

chart = ui.highchart({
    'title': False,
    'chart': {'type': 'bar'},
    'xAxis': {'categories': []},
    'series': [{'name': '股价', 'data': []}],
}).classes('w-full h-64')

def save_data():
    name = company_input.value.strip()
    price_str = price_input.value.strip()
    if not name or not price_str:
        ui.notify('请输入公司名称和有效的股票价格')
        return
    try:
        price = int(price_str)
    except ValueError:
        ui.notify('股票价格必须为整数')
        return

    company_names.append(name)
    stock_prices.append(price)

    # 更新图表配置
    chart.options['xAxis']['categories'] = company_names[:]
    chart.options['series'][0]['data'] = stock_prices[:]
    chart.update()

    # 清空输入框（可选）
    company_input.value = ''
    price_input.value = ''

ui.button('Save', on_click=save_data)




ui.run()