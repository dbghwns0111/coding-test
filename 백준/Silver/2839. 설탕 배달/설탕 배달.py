import sys
input = sys.stdin.readline

N = int(input())

status = True

for i in range (N//3):
    cnt = 0
    temp = N - 3*i
    if temp == 3:
        cnt = i+1
        status = True
        break
    if temp % 5 == 0:
        cnt = i + temp//5
        status = True
        break
    else:
        status = False
        continue

if status == True:
    print(cnt)
else:
    print(-1)
