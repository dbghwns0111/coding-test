# 1. 빠른 입력 설정, 필요한 모듈 불러오기
import sys
input = sys.stdin.readline

# 2. 미로의 크기 N(세로), M(가로) 입력받기
N, M = map(int, input().split())

# 3. 미로를 N줄 입력받아 2차원 리스트로 저장하기
maze = []
for _ in range(N):
    read_line = list(map(int, input().strip()))
    maze.append(read_line)

# 4. 각 칸까지의 거리를 기록할 방법 정하기
history = [[0] * M for _ in range(N)]


# 5. 상하좌우 이동 방법 정하기
neighbor = [(0,1),(0,-1),(-1,0),(1,0)] # 상 하 좌 우


# 6. 시작 칸 (1, 1)에서 탐색하기
start = (0,0)

from collections import deque
maze_deque = deque()

maze_deque.append(start)
history[start[0]][start[1]] = 1
while maze_deque:
    x, y = maze_deque.popleft()

    for tdlr in neighbor:
        nx = x + tdlr[0]
        ny = y + tdlr[1]
        if 0 <= (nx) < N and 0 <= (ny) < M:
            if maze[nx][ny] == 1:
                if history[nx][ny] == 0:
                    history[nx][ny] = history[x][y] + 1
                    maze_deque.append((nx, ny))

# 7. 도착 칸 (N, M)까지의 칸 수 출력하기
print(history[N-1][M-1])