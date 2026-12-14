class StuInfo():
    def __init__(self, name, age, address):
        self.name = name
        self.age = age
        self.address = address


student_list = []
for i in range(1, 11):
    while True:
        try:
            print(f"当前录入第{i}位同学的信息，总共需要录入10位同学的信息")
            name = input('请输入姓名:')
            age = int(input('请输入年龄:'))
            address = input('请输入地址:')
            student_info = StuInfo(name, age, address)
            student_list.append(student_info)
            if i < 10:
                print(f"第{i}位同学的信息录入完成，"
                      f"学生信息为：【学生姓名:{student_info.name}，学生年龄:{student_info.age}，学生地址为:{student_info.address}】，"
                      f"剩余{10 - i}位同学的信息")
            else:
                print('全部录入完毕!')
            break

        except ValueError:
            print("输入的年龄格式不正确，请重新输入。")
            # 重新开始当前循环
            continue
        except Exception as e:
            print(e)
            # 重新开始当前循环
            continue

