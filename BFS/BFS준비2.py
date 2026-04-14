from collections import deque

arr = [[0]*7 for i in range(7)]
arr[0][1] = 1
arr[0][2] = 1
arr[0][3] = 1
arr[2][4] = 1
arr[3][5] = 1
arr[3][6] = 1
ans = "ACBQTPR"


bfs_list = []


def BFS(V):
    queue = deque([V])
    while queue:
        v = queue.popleft()
        bfs_list.append(v)
        for i in range(7):
            if arr[v][i]==1:
                queue.append(i)
BFS(0)

for i in bfs_list:
    print(ans[i], end=" ")