import sys
from itertools import permutations as perm

input = sys.stdin.readline

n = int(input())
nums = list(map(int, input().split()))

if max(nums) > 50:
    print(0)
    exit(0)
elif max(nums) == 50:
    print(1)
    exit(0)

ret = 0
for temp in list(perm(range(n), n)):
    l1 = [nums[idx] for idx in temp]
    cumm_l1 = [0]
    for num in l1:
        cumm_l1.append(cumm_l1[-1] + num)

    temp_ret = 0
    for num in cumm_l1:
        if num >= 50:
            break
        if num + 50 in cumm_l1:
            temp_ret += 1
    ret = max(ret, temp_ret)

print(ret)
