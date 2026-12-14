from nicegui import ui

# ========== 第一个卡片：中国 ==========
# 创建一个基础的卡片容器，自动添加默认内边距和阴影效果
with ui.card():
    ui.label('欢迎来到中国')  # 卡片的标题标签

    # 使用 tight() 创建紧凑型卡片（无内边距）
    # 适合图片占满宽度的场景，然后通过 card_section 添加文字区域
    with ui.card().tight():
        ui.image('中国.png')  # 显示图片，图片会占满卡片宽度
        with ui.card_section():  # 卡片内容区，自动添加内边距
            ui.label('中国是一个社会主义国家')  # 图片下方的说明文字

# ========== 第二个卡片：美国 ==========
# 同样的布局结构展示美国信息
with ui.card():
    ui.label('欢迎来到美国')

    with ui.card().tight():
        ui.image('美国.png')
        with ui.card_section():
            ui.label('美国是一个自由主义国家')


# 启动 NiceGUI 应用
ui.run()
