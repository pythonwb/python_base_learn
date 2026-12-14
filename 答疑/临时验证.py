def get_subsets(lst):
    if not lst:
        return []

    subsets = get_subsets(lst[1:])
    # print(subsets)
    return subsets + [subset + [lst[0]] for subset in subsets] + [[lst[0]]]


min_number = 1
max_number = 4


def get_subsets_with_pruning(lst, current_sum, start_index, path, result):
    if current_sum > max_number:
        return
    if min_number < current_sum <= max_number:
        result.append(current_sum)

    for i in range(start_index, len(lst)):
        if current_sum + lst[i] + sum(lst[i + 1:]) < min_number:
            return
        get_subsets_with_pruning(lst, current_sum + lst[i], i + 1, path + [lst[i]], result)


lst = list(range(1, 5))


def get_subsets_with_pruning2(lst, result):
    start_index=0
    path = []
    current_sum=0
    if current_sum > max_number:
        return
    if min_number <= current_sum <= max_number:
        result.append(current_sum)

    for i in range(start_index, len(lst)):
        if current_sum + lst[i] + sum(lst[i + 1:]) < min_number:
            return
        get_subsets_with_pruning2(lst, result)
    current_sum += lst[i]
    path += [lst[i]]
    start_index += 1


if __name__ == '__main__':
    r1 = get_subsets(lst)
    print(r1)
    result_lst = []
    result_lst2 = []
    r2 = get_subsets_with_pruning(lst,0,0,[], result=result_lst)
    r3 = get_subsets_with_pruning2(lst,result=result_lst2)
    print(r2)
    print(r3)
