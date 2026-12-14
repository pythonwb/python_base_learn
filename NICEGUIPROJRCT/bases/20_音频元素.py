from random import seed

from nicegui import ui
with ui.row():
    # 创建一个音频播放器，加载指定的音频源
    a = ui.audio('https://cdn.pixabay.com/download/audio/2022/02/22/audio_d1718ab41b.mp3')

    # 监听音频的 'ended' 事件，当音频播放结束时，在页面右上角弹出中文通知
    a.on('ended', lambda _: ui.notify('音频播放完毕'))

    # 添加一个静音按钮，点击时给音频组件添加 'muted' 属性
    # icon='volume_off' 表示静音图标，.props('outline') 表示按钮为镂空边框样式
    ui.button(on_click=lambda: a.props('muted'), icon='volume_off').props('outline')

    # 添加一个取消静音按钮，点击时移除音频组件的 'muted' 属性
    # icon='volume_up' 表示取消静音图标
    ui.button(on_click=lambda: a.props(remove='muted'), icon='volume_up').props('outline')



# 创建一个音频播放器，加载指定的音频源



with ui.row():
    song = ui.audio(r"C:\Users\USER\Music\周杰伦_青花瓷.mp3")


    song.on('start', lambda _: ui.notify('音频播放开始'))

    # 监听音频的 'ended' 事件，当音频播放结束时，在页面右上角弹出中文通知
    song.on('ended', lambda _: ui.notify('音频播放完毕'))

    ui.button('播放',on_click=lambda: song.play(), icon='play_arrow',color='green').props('outline')

    ui.button('停止',on_click=lambda: song.pause(), icon='stop',color='red').props('outline')


    ui.button('跳转到45s',on_click=lambda: song.seek(45), icon='fast_forward',color='pink').props('outline')





    # 添加一个静音按钮，点击时给音频组件添加 'muted' 属性
    # icon='volume_off' 表示静音图标，.props('outline') 表示按钮为镂空边框样式
    ui.button(on_click=lambda: a.props('muted'), icon='volume_off').props('outline')

    # 添加一个取消静音按钮，点击时移除音频组件的 'muted' 属性
    # icon='volume_up' 表示取消静音图标
    ui.button(on_click=lambda: a.props(remove='muted'), icon='volume_up').props('outline')



ui.run()
