import sys
input = sys.stdin.readline

num = int(input())
stack = []

for i in range(num):
    line = input().split()
    match line[0]:
        case 'push':
            stack.append(line[1])
        case 'pop':
            if not stack:
                print(-1)
            else:
                print(stack.pop())
        case 'size':
            print(len(stack))
        case 'empty':
            if not stack:
                print(1)
            else:
                print(0)
        case 'top':
            if not stack:
                print(-1)
            else:
                print(stack[-1])