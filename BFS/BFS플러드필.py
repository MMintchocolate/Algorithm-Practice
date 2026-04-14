arr = [[0]*5 for i in range(5)]
a,b = map(int, input().split())
arr[a][b] = 1

def vector(y,x):
    x_v = [0,1,0,-1]
    y_v = [-1,0,1,0]

    for i in range(4):
        n_x = x + x_v[i]
        n_y = y + y_v[i]
        if 0<=n_x<5 and 0<=n_y<5 and arr[n_y][n_x]==0:
            arr[n_y][n_x]=arr[y][x]+1

def BFS(i,j):

