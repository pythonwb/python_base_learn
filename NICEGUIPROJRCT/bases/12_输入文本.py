from nicegui import ui


# 输入文本,基础演示
ui.input(label='Text', placeholder='开始输入',
         on_change=lambda e: result.set_text('您输入了: ' + e.value),
         validation={'太长了!': lambda value: len(value) < 20})
result = ui.label()

# 输入文本发送消息

name =ui.input(label='姓名', placeholder='请输入姓名')




messages= ui.input(label="信息", placeholder='请输入信息')

label =ui.label()

def send_message():
    ui.chat_message(text=str(messages.value), name=str(name.value),
                    avatar="https://lf-flow-web-cdn.doubao.com/obj/flow-doubao/doubao/web/doubao_avatar.png" # 头像
                    )

button = ui.button('发送消息',on_click=lambda :send_message())
ui.run()