"""
演示工厂模式
"""


class Personal:
    pass


class Worker(Personal):
    pass


class Student(Personal):
    pass


class Teacher(Personal):
    pass


class Personal_Factory:
    def get_personal(self, selected):
        if selected == "w":
            return Worker()
        elif selected == "s":
            return Student()
        else:
            return Teacher()


pf = Personal_Factory()
wk = pf.get_personal('w')
st = pf.get_personal('s')
te = pf.get_personal('t')
