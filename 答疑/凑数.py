import pandas as pd
import time

min_number = 100000
max_number = 105000
df = pd.read_excel("./示例文件/凑数.xlsx", usecols=[0])
lst = sorted(df['数据'].dropna().to_list())


def get_subsets(lst):
    if not lst:
        return []

    subsets = get_subsets(lst[1:])
    return subsets + [subset + [lst[0]] for subset in subsets] + [[lst[0]]]


start_time = time.time()
result_lst = []

for sub_number in get_subsets(lst):
    sub_sum = sum(sub_number)
    if min_number < sub_sum <= max_number:
        result_lst.append(sub_sum)

end_time = time.time()

# print(result_lst)
print(end_time - start_time)
print(len(result_lst))


def get_subsets_with_pruning(lst, target_sum, current_sum, start_index, path, result):
    if current_sum > max_number:
        return
    if min_number <= current_sum <= max_number:
        result.append(current_sum)

    for i in range(start_index, len(lst)):
        if current_sum + lst[i] + sum(lst[i + 1:]) < min_number:
            return
        get_subsets_with_pruning(lst, target_sum, current_sum + lst[i], i + 1, path + [lst[i]], result)


start_time = time.time()
result_lst = []
get_subsets_with_pruning(lst, max_number, 0, 0, [], result_lst)
end_time = time.time()

# print(result_lst)
print(end_time - start_time)
print(len(result_lst))
