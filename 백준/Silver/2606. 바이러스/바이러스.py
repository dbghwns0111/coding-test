import sys
input = sys.stdin.readline

# 입력
N = int(input())
P = int(input())

cnt = 0

# 그래프 저장
graph = [[] for _ in range (N+1)]

for _ in range(P):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

virus_history = {}
for i in range(N+1):
    if i == 1:
        virus_history[i] = True
    else:
        virus_history[i] = False

# 탐색
def dfs(v):
    virus_history[v] = True
    for neighbor in graph[v]:
        if virus_history[neighbor] == False:
            dfs(neighbor)

# 출력
dfs(1)

for value in virus_history.values():
    if value == True:
        cnt +=1
        
print(cnt-1)
