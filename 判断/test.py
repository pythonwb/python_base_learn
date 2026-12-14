def max_rmb(n):
    # 创建一个列表用于保存已经计算过的面值对应的最大RMB数
    memo = [0] * (n + 1)

    for i in range(1, n + 1):
        # 直接兑换成RMB的情况
        direct_exchange = i
        print(direct_exchange)

        # 按照取整方法兑换成RMB的情况
        integer_exchange = memo[i // 2] + memo[i // 3] + memo[i // 4]
        print(integer_exchange)

        # 取两种情况中的最大值作为当前面值对应的最大RMB数
        memo[i] = max(direct_exchange, integer_exchange)
        print(memo)

    return memo[n]

# 测试
n = 25
max_rmb_amount = max_rmb(n)
print("面值{}可获得的最大RMB数为: {}".format(n, max_rmb_amount))

n = 123
max_rmb_amount = max_rmb(n)
print("面值{}可获得的最大RMB数为: {}".format(n, max_rmb_amount))