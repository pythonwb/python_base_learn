# 从 flask 包中导入 Flask 类
from flask import Flask

# 使用Flask类创建一个app对象
# __name__:代表当前app.py这个模块
# 1, 以后出现bug, 他可以帮助我们迅速定位文件
# 2.对于寻找模版文件有一个相对路径


app = Flask(__name__)


# 创建一个路由和视图函数的映射
# 定义一个路由的装饰器
@app.route('/')
def hello_world():  # put application's code here
    return 'Welcome to the world of python-flask!'


# 1. debug 模式s
# 1.1.1开启debug 模式后,只要修改代码后保存,就会自动重新加载更新,不需要手动重启项目
# 1.1.2 如果开发的时候出现bug,在浏览器上就能看见出错的信息


# 2.修改host:
# 主要作用:让其他电脑能够访问我电脑的Flask 项目


# 3.修改port端口号
# 主要作用如何5000端口被其他程序占用了,那么可以通过修改port 来监听端口号




if __name__ == '__main__':
    app.run()
