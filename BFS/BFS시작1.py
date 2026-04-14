from collections import deque

arr = list([] for i in range(5))
arr[0] = [1,2]
arr[1] = [0,2]
arr[2] = [0,1,3]
arr[3] = [2,4]
arr[4] = [3]
ans = "ABCDE"

bfs_list = [] 
bfs_visited = [False]*5
def BFS(n):
    queue = deque()
    bfs_list.append(n)
    queue.append(n)
    bfs_visited[n] = True
    while queue:
        v = queue.popleft()
        for i in range(len(arr[v])):
            next = arr[v][i]
            if bfs_visited[next]==True: continue
            queue.append(next)
            bfs_list.append(next)
            bfs_visited[next] = True
            
k = int(input())
BFS(k)
for i in bfs_list:
    print(ans[i], end = " ")