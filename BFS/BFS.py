from collections import deque

arr = list([] for i in range(7))
arr[5] = [3,1]
arr[3] = [2]
arr[1] = [4]
arr[4] = [0,6]

bfs_list = []


def BFS(V):
    queue = deque([V])

    while queue:
        v = queue.popleft()
        bfs_list.append(v)
        for i in range(len(arr[v])):
            next = arr[v][i]
            queue.append(next)
BFS(5)
print(*bfs_list)