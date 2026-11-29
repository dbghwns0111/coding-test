import sys
input = sys.stdin.readline

N = int(input())
nums = list(map(int, input().split()))
nums.sort()

M = int(input())
target = list(map(int, input().split()))

result = []

for X in target:
    fst = 0
    end = len(nums)-1
    while((end-fst) >= 0):
        index = (end + fst)//2
        if X == nums[index]:
            result.append(1)
            break
        elif X > nums[index]:
            fst = index+1

        elif X < nums[index]:
            end = index-1
    else:
        result.append(0)

print('\n'.join(map(str,result)))