# # amount = int(input('请输入你的面额'))
# # list_1 = [2, 3, 4]
#
#
#
# def max_money(amount):
#     star_money = amount
#     list_1 = [2, 3, 4]
#     count_sum = []
#     while True:
#         for i in list_1:
#             if int(amount/ i) >=1:
#                 count_sum.append(int(amount // i))
#             else:
#                 continue
#
#             end_money = sum(count_sum)
#             if end_money >= amount:
#                 print(end_money)
#                 continue
#             else:
#                 print(amount)
#                 break
#             list_1 = count_sum
#
#
# max_money(25)
n = 25
memo = [0] * (n + 1)
print(memo)
