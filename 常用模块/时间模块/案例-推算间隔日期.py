# 需求,编写一个程序要求输入开始日期和结束日期,可以推算日期间隔

from datetime import datetime
from datetime import timedelta


def delate(x, y):
    dt1 = datetime.strptime(x, '%Y年%m月%d日')
    dt2 = datetime.strptime(y, '%Y年%m月%d日')
    diff= (dt2-dt1).days
    return diff

# 需求,编写一个程序要求输入开始日期和时间间隔,可以推算结束日期

def cal_enddate(star_date,day):
    dt1 = datetime.strptime(star_date,'%Y年%m月%d日')
    day_number=timedelta(day)
    end_date = dt1+day_number
    print(f"你输入的起始日期为:{star_date}\n时间间隔为:{day}\n结束日期为:{end_date}")

    return end_date







if __name__ == '__main__':
    # star_time = input("请输入开始时间(格式为2021年02月01日):")
    # end_time = input("请输入结束时间(格式为2021年02月01日):")
    # print(delate(star_time, end_time))
   cal_enddate(input("请输入开始时间(格式为2021年02月01日):"),10)

