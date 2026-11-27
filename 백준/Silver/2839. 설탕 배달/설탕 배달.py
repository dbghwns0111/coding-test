import sys
input = sys.stdin.readline

N = int(input())

cnt = -1

for i in range(N//3 + 1):
    remain = N - 3*i

    if remain % 5 == 0:
        cnt = i + remain//5
        break

print(cnt)
