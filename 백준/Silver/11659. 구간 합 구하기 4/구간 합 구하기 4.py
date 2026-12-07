import sys
input = sys.stdin.readline

N, M = map(int, input().split())

num_list = list(map(int, input().split()))
matrix = []
result= []

for index in range(N+1):
    if index == 0:
        matrix.append(0)
    else:
        matrix.append(matrix[index-1]+num_list[index-1])

for _ in range(M):
    i, j = map(int, input().split())
    total = matrix[j] - matrix[i-1]
    result.append(total)

print('\n'.join(map(str, result)))