def recursive(row):
    global cnt

    if row == N:
        cnt+=1
        return

    for col in range(N):
        if col_visited[col] == 1: continue

        if dia1_visited[col+row] == 1: continue

        if dia2_visited[col - row + N -1] == 1: continue

        col_visited[col] = 1
        dia1_visited[col+row] = 1
        dia2_visited[col - row + N -1] = 1

        recursive(row+1)

        col_visited[col] = 0
        dia1_visited[col+row] = 0
        dia2_visited[col - row + N - 1] = 0

N = int(input())
cnt = 0

col_visited = [0]*N
dia1_visited = [0]*(N*2-1) # col + row 값이 같은거 /
dia2_visited = [0]*(N*2-1) # \ 방향 col - row



recursive(0)
print(cnt)