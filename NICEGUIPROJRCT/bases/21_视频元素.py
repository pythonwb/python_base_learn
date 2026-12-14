from nicegui import ui



vido = ui.video(r"C:\Users\USER\Videos\海浪.mp4")
vido.on('start', lambda _: ui.notify('视频播放开始'))
# 监听视频的 'ended' 事件，当视频播放结束时，在页面右上角弹出中文通知
vido.on('ended', lambda _: ui.notify('视频播放完毕'))



with ui.row():

    ui.button('播放',on_click=lambda: vido.play(), icon='play_arrow',color='green').props('outline')

    ui.button('停止',on_click=lambda: vido.pause(), icon='stop',color='red').props('outline')

    ui.button('跳转到第5s',on_click=lambda :vido.seek(5), icon='fast_forward',color='pink').props('outline')


ui.run()