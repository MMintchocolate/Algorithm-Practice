from collections import deque

N,M = map(int, input().split ())

arr = [[0]*(N+1) for i in range(N+1)]
for i in range(M):
    a,b = map(int, input().split())
    arr[a][b] = 1
    arr[b][a] = 1


loc, max_cnt = map(int, input().split())

bfs_visited = [False]*(N+1)
cnt_list = [0]*(N+1)

def DFS(start):
    queue = deque([start])
    bfs_visited[start] = True
    cnt = 0
    while queue:
        v = queue.popleft()
        for i in range(1,N+1):
            if arr[v][i]==0 or bfs_visited[i]==True: continue
            cnt_list[i] = cnt+1
            queue.append(i)
            bfs_visited[i] = True
        cnt+=1


DFS(loc)
result = 0
for i in cnt_list:
    if i<=max_cnt:
        result+=1
print(cnt_list)
print(result)

