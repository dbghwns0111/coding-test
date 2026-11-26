import sys
input = sys.stdin.readline

num = int(input())
stack = []
result = []

for _ in range(num):
    line = input().split()

    if line[0] == 'push':
        stack.append(int(line[1]))
    elif line[0] == 'pop':
        if not stack:
            result.append(-1)
        else:
            result.append(stack.pop())
    elif line[0] == 'size':
        result.append(len(stack))
    elif line[0] == 'empty':
        if not stack:
            result.append(1)
        else:
            result.append(0)
    elif line[0] == 'top':
        if not stack:
            result.append(-1)
        else:
            result.append(stack[-1])

print('\n'.join(map(str,result)))