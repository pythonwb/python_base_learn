from nicegui import ui

# 操纵杆元素

from nicegui import ui

ui.joystick(
    color='blue', size=50,
    on_move=lambda e: coordinates.set_text(f'{e.x:.3f}, {e.y:.3f}'), # 在移动时回调调用
    on_end=lambda _: coordinates.set_text('0, 0'),
).classes('bg-slate-300') # 设置操纵杆的背景颜色

coordinates = ui.label('0, 0')

ui.run()

