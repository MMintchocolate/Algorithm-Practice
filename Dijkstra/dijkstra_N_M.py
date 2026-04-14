import sys
sys.stdin = open("NM.txt", "r")

import heapq
N, M = map(int, input().split())

arr = [list(map(int, input().split())) for i in range(N)]


result = [[float('inf')]*M for i in range(N)]
result[0][0] = 0
def sol(y,x):
    dx = [0,1,0,-1]
    dy = [-1,0,1,0]
    heap = [(arr[y][x], y,x)]
    while heap:
        dist, now_y, now_x = heapq.heappop(heap)
        for i in range(4):
            nx = now_x + dx[i]
            ny = now_y + dy[i]
            if nx<0 or nx >= M or ny < 0 or ny>=N: continue
            new_dist = arr[ny][nx]
            dist_sum = dist+new_dist
            if dist_sum<result[ny][nx]:
                result[ny][nx]=dist_sum
                heapq.heappush(heap, (result[ny][nx], ny, nx))
            

    return result[N-1][M-1]


print(sol(0,0))




