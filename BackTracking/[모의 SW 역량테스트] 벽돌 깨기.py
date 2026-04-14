T = int(input())

def boom(a,b, boom):
    global cnt
    v_x = [-1,1] # 좌 우
    v_y = [1,-1] # 상 하
    for i in range(2):
        for j in range(1,boom):
            nx = b + j*v_x[i]
            if 0<=nx<H and rotated_arr[a][nx]!=0:
                if boom-i >= rotated_arr[a][nx]:
                    new_boom = rotated_arr[a][nx]

                    break
                Left = min(b, nx)
                Right = max(b, nx)




    return

for tc in range(1,T+1):
    N, W, H = map(int, input().split())
    arr = [list(map(int, input().split())) for i in range(H)]
    arr_visited = [[0]*W for i in range(H)]
    rotated_arr = [list(i) for i in zip(*arr[::-1])]

    cnt = 0
    for i in range(W):
        for j in range(H):
            li = []
            if rotated_arr[i][j] == 0: continue
            boom = rotated_arr[i][j]
            rotated_arr[i][j] = 0
            sol(i,j,boom)
            rotated_arr[i][j] = boom