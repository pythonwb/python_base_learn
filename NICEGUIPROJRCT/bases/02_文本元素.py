from nicegui import ui

# 创建一个文本标签
ui.label("欢迎来到webUI的世界")

# 创建一个一链接
ui.link("百度",  # 链接元素的名称
        "https://www.baidu.com"  # 链接的URL
        )

# 创建一个聊天消息元素
ui.chat_message("你好，我是豆包",  # 消息内容
                "robot",  # 发送者
                "2022-01-01 12:00:00",  # 发送时间
                avatar="https://lf-flow-web-cdn.doubao.com/obj/flow-doubao/doubao/web/doubao_avatar.png"  # 发送者头像
                )


ui.chat_message("你好，我是deepseek",  # 消息内容
                "robot",  # 发送者
                "2022-01-01 12:00:00",  # 发送时间
                avatar="https://cdn.deepseek.com/platform/favicon.png"  # 发送者头像
                )
# 文本加粗
ui.markdown("This is **Markdown**")

"""
ui.mermaid(...)：这是调用 ui 模块中的 mermaid 函数。该函数接收一个包含 Mermaid 语法的字符串，并将其渲染为可视化的图表显示在输出单元格中。
"graph LR\nA-->B\nB-->C"：这是传递给函数的字符串参数，它定义了图表的内容和结构。
graph LR：声明这是一个从左到右（Left to Right）布局的有向图。
\n：代表换行符，用于分隔图表定义中的不同部分。
A-->B：定义了一个从节点 A 指向节点 B 的箭头（连接）。
B-->C：定义了一个从节点 B 指向节点 C 的箭头。
"""
ui.mermaid("graph LR\nA-->B\nB-->C")

# 嵌入HTML
ui.html("<h1>Hello, world!</h1>")

ui.run()