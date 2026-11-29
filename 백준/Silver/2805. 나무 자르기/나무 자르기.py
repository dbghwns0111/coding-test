import sys
input = sys.stdin.readline

read_line = list(map(int, input().split()))
N = read_line[0]
M = read_line[1]

trees = list(map(int, input().split()))

fst = 1
end = max(trees)

max_height = 0
while (fst <= end):
    height = (fst + end) // 2
    result = 0
    
    for tree in trees:
        remain = tree - height 
        if remain > 0:
            result += remain

    if result >= M:
        fst = height+1
        max_height = height
    else:
        end = height-1

print(max_height)