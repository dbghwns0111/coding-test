import sys
input = sys.stdin.readline

N = int(input())

for i in range(N):
    read_line = input()
    vps = 0
    for i in range(len(read_line)):
        if read_line[i] == '(':
            vps += 1
        elif read_line[i] == ')':
            vps -= 1
            
        if vps < 0:
            break
        
    if vps == 0:
        print("YES")
    else:
        print("NO")