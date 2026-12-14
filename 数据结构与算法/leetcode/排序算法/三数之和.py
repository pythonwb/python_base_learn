# 给你一个整数数组 nums ，判断是否存在三元组 [nums[i], nums[j], nums[k]] 满足 i != j、i != k 且 j != k ，
# 同时还满足 nums[i] + nums[j] + nums[k] == 0 。
# 请你返回所有和为 0 且不重复的三元组。
#
# 注意：答案中不可以包含重复的三元组
# https://leetcode.cn/problems/3sum/description/


def threeSum(nums: list[int]) -> list[list[int]]:
    l = []
    # 循环此列表,从第一个位置起拿一个元素,然后再从后面的列表拿两个元素
    for i in range(0, len(nums) - 1):
        first = nums[i]  # 第一个元素
        # 开始拿第二个元素
        # 剩下的列表为
        s_nums = nums[i + 1:]
        if nums  is not  None:
            for j in range(0, len(s_nums) - 1):
                if j <= len(nums) - 1:
                    second = s_nums[j]
                    # 第三层循环
                    # 最后的列表为:
                    t_nums = s_nums[j + 1:]
                    if t_nums is not None:

                        for k in t_nums:
                            if k <= len(nums) - 1:
                                three = t_nums[j]
        r = first + second + three
        if r == 0:
            l.append([first, second, three])
    return l


num = [-1, 0, 1, 2, -1, -4]
print(threeSum(num))
