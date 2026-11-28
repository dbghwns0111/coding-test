import sys
input = sys.stdin.readline

N = int(input())
list_nums = input().split()
set_nums = set(list_nums)


dic = {}
for x in set_nums:
    dic[x] = 0

M = int(input())
target = input().split()

result = []
for key in target:
    if key in dic:
        result.append(1)
    else:
        result.append(0)

print('\n'.join(map(str,result)))