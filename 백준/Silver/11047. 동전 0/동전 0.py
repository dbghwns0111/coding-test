# 1. 빠른 입력 설정
import sys
input = sys.stdin.readline

# 2. 동전 종류 수 N과 목표 금액 K 입력받기
N, K = map(int, input().split())

# 3. 동전 가치 N개를 입력받아 저장하기
#    - 주의: 이번에는 한 줄에 하나씩 들어온다
coins = []
for _ in range(N):
    coins.append(int(input()))

# 4. 사용한 동전 개수를 셀 변수 준비하기
cnt = 0

# 5. 동전을 하나씩 살펴보면서, 그 동전을 몇 개 쓸지 정하고 남은 금액과 개수를 갱신하기
remain = K
for coin in reversed(coins):
    if coin <= remain:
        cnt += remain // coin
        remain = remain % coin

# 6. 사용한 동전 개수 출력
print(cnt)