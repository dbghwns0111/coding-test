import sys
input = sys.stdin.readline

T = int(input())

for i in range(T):
    H, W, N = map(int, input().split())

    if (N % H == 0):
        floor = H
        number = N // H
    else:
        floor = N % H
        number = N // H + 1

    if number < 10:
        room = str(floor) + '0' + str(number)
    else:
        room = str(floor) + str(number)

    print(room)