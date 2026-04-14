from collections import deque


start, end = map(int, input().split())

arr = [[0]*5 for i in range(5)]

arr[0][1] = 1
arr[0][4] = 1
arr[1][3] = 1
arr[1][4] = 1
arr[2][0] = 1
arr[3][0] = 1
arr[3][2] = 1

ans = "ABCDE"

bfs_list = []
bfs_visited = [False]*5

def BFS(n):
    cnt = 1
    queue = deque([n])
    bfs_list.append(n)
    bfs_visited[n] = True
    while queue:
        v = queue.popleft()
        for i in range(5):
            if arr[v][i] == 0 or bfs_visited[i]==True : continue
            queue.append(i)
            bfs_list.append(i)
            bfs_visited[i] = True
            if i==end:
                return cnt
        cnt+=1
print(BFS(start))