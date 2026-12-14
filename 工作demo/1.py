def max_subarray_sum(arr):
    n = len(arr)
    max_sum = float('-inf')

    for i in range(n):
        curr_sum = 0
        for j in range(i, n):
            curr_sum += arr[j]
            max_sum = max(max_sum, curr_sum)

        curr_sum = 0
        deleted = False
        for j in range(n):
            if j == i:
                deleted = True
                continue
            if not deleted:
                curr_sum += arr[j]
            else:
                curr_sum = max(curr_sum + arr[j], arr[j])
            max_sum = max(max_sum, curr_sum)

    return max_sum


arr1 = [1, -2, 0, 3]
print(max_subarray_sum(arr1))

arr2 = [1, 2, -3, 45]
print(max_subarray_sum(arr2))
