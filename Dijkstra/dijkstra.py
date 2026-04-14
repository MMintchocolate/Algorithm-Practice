import sys
sys.stdin = open("dijkstra.txt", "r")

import heapq
T = int(input())

dy = [-1,1,0,0]
dx = [0,0,-1,1]

def dijkstra():
    # 누적거리, y,x
    pq = [(0,0,0)]
    dists = [[float('inf')]*N for i in range(N)]
    dists[0][0] = 0

    while pq:
        dist, y, x = heapq.heappop(pq)

        for i in range(4):
            ny = y+dy[i]
            nx = x+dx[i]
            if ny<0 or ny>=N or nx < 0 or nx>=N:
                continue 
        
            new_dist = dist + graph[ny][nx]

            if dists[ny][nx] > new_dist:
                heapq.heappush(pq, (new_dist, ny, nx))
                dists[ny][nx] = new_dist

    return dists[N-1][N-1]


for tc in range(1, T+1):
    N = int(input())
    graph = [list(map(int, input())) for i in range(N)]
    
    result = dijkstra()
    print(f"#{tc} {result}")