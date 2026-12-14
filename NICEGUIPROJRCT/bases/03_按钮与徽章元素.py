from math import inf

from  nicegui import ui

# 创建一个按钮
ui.button('Click me',
          color='red',
          on_click=lambda: ui.label("You clicked the button!") # 点击按钮后显示一个标签
          )


# 点击按钮后出现链接
ui.button(' 百度',
          color='green',
          on_click=lambda: ui.link("百度首页",  # 链接元素的名称
                                   "https://www.baidu.com"  # 链接的URL
                                   )
          )


# 点击按钮直接跳转

ui.button('百度',
          color='red',
          on_click=lambda: ui.run_javascript('window.open("https://www.baidu.com", "_blank")')
          )
# 显示notify对象

ui.button('Click me',
          color='yellow',
          on_click=lambda: ui.notify("You clicked the button!") # 点击按钮后显示一个标签
          )


# 代码功能
# 创建一个粉色按钮，显示文本"Click me"
# 按钮上悬浮显示一个红色徽章，初始显示数字"0"
# 每次点击按钮时，徽章上的数字会增加1
with ui.button('Click me',color='pink',on_click=lambda:badge.set_text(int(badge.text)+1)):
    badge=ui.badge(text='0',color='red').props('floating')# 置徽章为浮动样式，使其悬浮在按钮上

ui.run()