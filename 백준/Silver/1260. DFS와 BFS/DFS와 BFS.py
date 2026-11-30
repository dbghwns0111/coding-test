import sys
sys.setrecursionlimit(5000)

from collections import deque

input = sys.stdin.readline

N, M, V = map(int, input().split())

graph = [[] for _ in range(N+1)]

for _ in range(M):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

for neighbors in graph:
    neighbors.sort()

dfs_history = {}
for i in range(N+1):
    dfs_history[i] = False

def dfs(v):
    dfs_history[v] = True
    print(v, end=' ')
    for neighbor in graph[v]:
        if dfs_history[neighbor] == False:
            dfs(neighbor)

dfs(V)
print()

bfs_history = {}
for i in range(N+1):
    bfs_history[i] = False

bfs_deque = deque()

def bfs(v):
    bfs_history[v] = True
    bfs_deque.append(v)
    while bfs_deque:
        popped = bfs_deque.popleft()
        print(popped, end=' ')
        for neighbor in graph[popped]:
            if bfs_history[neighbor] == False:
                bfs_history[neighbor] = True
                bfs_deque.append(neighbor)

bfs(V)