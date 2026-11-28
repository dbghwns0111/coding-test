import sys
input = sys.stdin.readline

N = int(input())
list_1 = input().split()

dic = {}
for i in range(N):
    dic[list_1[i]] = 0

M = int(input())
list_2 = input().split()

for key in list_2:
    if key in dic:
        print(1)
    else:
        print(0)