from itertools import permutations

numbers = [0, 1, 2, 3, 4, 5]
perms = list(permutations(numbers, 3))
print(len(perms))

count = 0
result = set()
for perm in perms:
    num = perm[0] * 100 + perm[1] * 10 + perm[2]
    if num % 3 == 0 and perm[0] != 0:
        result.add(num)
        count += 1

print("共{}种组合".format(count))
print(result)
