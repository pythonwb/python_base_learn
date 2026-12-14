# 从 nicegui 库中导入 ui 模块，用于构建用户界面
from nicegui import ui

# 创建第一个旋钮控件
# 参数 0.3：设置旋钮的初始值为 0.3（通常范围是 0.0 到 1.0）
# show_value=True：在旋钮内部或旁边显示当前的数值


knob = ui.knob(0.3, show_value=True,on_change=lambda :set())



def set():
    voice.set_text(f"当前音量大小为:{str(knob.value)}")



# 创建第二个旋钮控件，并使用 with 语句在其内部添加子元素
# color='orange'：设置旋钮活动部分（已旋转的部分）的颜色为橙色
# track_color='grey-2'：设置旋钮轨道（未旋转的底色）的颜色为浅灰色 (grey-2)
# .bind_value(knob, 'value')：将此旋钮的值与第一个旋钮(knob)的'value'属性进行双向绑定
# 双向绑定意味着：无论旋转哪一个旋钮，另一个旋钮的值都会自动同步更新
with ui.knob(color='orange', track_color='grey-2').bind_value(knob, 'value'):
    # 在第二个旋钮的中心添加一个图标
    # 'volume_up' 是 Material Icons 中的图标名称，表示“音量增大/扬声器”
    ui.icon('volume_up')


# 设置一个音量显示标签
voice =ui.label(f"当前音量大小为:{str(knob.value)}")

# 启动 NiceGUI 应用程序，开启 Web 服务器并在浏览器中渲染界面
# 默认情况下会在本地 8080 端口启动服务
ui.run()
