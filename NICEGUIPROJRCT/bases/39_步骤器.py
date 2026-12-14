from nicegui import ui

# 创建一个步骤条，并赋值给变量 stepper 以便后续控制
# .props('vertical')：设置步骤条为垂直方向显示（默认是水平方向）
# .classes('w-full')：添加 CSS 类，使步骤条宽度占满父容器 (w-full = width: 100%)
with ui.stepper().props('vertical').classes('w-full') as stepper:

    # 第一步：预热
    with ui.step('预热'):  # 步骤的标题
        ui.label('将烤箱预热到 350 度')  # 步骤内的说明文字

        # 创建步骤导航区域，用于放置控制步骤前进/后退的按钮
        with ui.stepper_navigation():
            # '下一步' 按钮，点击时调用 stepper.next() 方法跳转到下一步
            ui.button('下一步', on_click=stepper.next)

    # 第二步：配料
    with ui.step('配料'):
        ui.label('将配料混合均匀')

        with ui.stepper_navigation():
            ui.button('下一步', on_click=stepper.next)
            # '上一步' 按钮，点击时调用 stepper.previous() 返回上一步
            # .props('flat')：给按钮添加扁平化属性，使其没有背景色和阴影，看起来更轻量
            ui.button('上一步', on_click=stepper.previous).props('flat')

    # 第三步：烘烤
    with ui.step('烘烤'):
        ui.label('烘烤 20 分钟')

        with ui.stepper_navigation():
            # '完成' 按钮，使用 lambda 匿名函数触发一个通知弹窗
            # ui.notify() 会在页面右上角弹出提示，type='positive' 使其显示为绿色成功样式
            ui.button('完成', on_click=lambda: ui.notify('太棒了！', type='positive'))
            ui.button('上一步', on_click=stepper.previous).props('flat')

# 运行 NiceGUI 应用
ui.run()
