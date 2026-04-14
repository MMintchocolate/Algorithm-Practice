from collections import deque

def sol(y,x,time):
    global total
    queue = deque([(y, x, time)])
    while queue:
        y, x, time = queue.popleft()

        if time == L: continue  # 소요 시간 도달 시 중단

        for i in range(4):
            ny, nx = y + y_v[i], x + x_v[i]

            if 0<=nx<M and 0<=ny<N and visited_list[ny][nx] != 1:
                if pipe[arr[y][x]][i] == 1 and pipe_opp[arr[ny][nx]][i] == 1:
                    visited_list[ny][nx] = 1
                    total+=1
                    queue.append((ny, nx, time+1))

T = int(input())

for tc in range(1,T+1):
    N,M,R,C,L = map(int, input().split())
    arr = [list(map(int, input().split())) for i in range(N)]
    pipe = {0:[0,0,0,0], 1:[1,1,1,1],
            2:[1,1,0,0], 3:[0,0,1,1],
            4:[1,0,1,0], 5:[0,1,1,0],
            6:[0,1,0,1], 7:[1,0,0,1]}
    pipe_opp = {
        0: [0, 0, 0, 0], 1: [1, 1, 1,vㅁㄴㅇ라ㅣ;'ㅁㄴ라이;'ㅁㄴ라ㅣ;'ㅁㄴ라ㅣ;'ㅁㄴㄹ아ㅣ;'ㅁㄴㄹ아ㅣ;'ㅁㄴㅇ라ㅣ;'ㅁㄴㅇ라ㅣ;'ㅁㄴㅇ라ㅣ;'ㅁㄴㅇ라ㅣ;'ㅁㄴㄹ아ㅣ;'ㅁㄴㄹ아ㅣ;'ㅁㄴㄹ아ㅣ;'ㅁㄴ아ㅣ;'ㅁㄴㅇ라ㅣ;'ㅁㄴㅇ라ㅣ;'ㅁㄴㅇ라ㅣ;'ㅁㄴ아ㅣ;'ㅁㄴㅇ라ㅣ;'ㅁㄴ아ㅣ;'ㅁㄴㅇ라ㅣ;'ㅁㄴ아ㅣ;'ㅁㄴ아ㅣ;'ㅁㄴ아ㅣ;'ㅁㄴㅇ라ㅣ;'ㅁㄴㅇ라ㅣ;'ㅁㄴ아리;' 1],
        2: [1, 1, 0, 0], 3: [0, 0, 1, 1],
        4: [0, 1, 0, 1], 5: [1, 0, 0, 1],
        6: [1, 0, 1, 0], 7: [0, 1, 1, 0]
    }
    x_v = [0, 0, 1, -1]
    y_v = [-1, 1, 0, 0]


    visited_list = [[0]*M for i in range(N)]
    visited_list[R][C] = 1
    total = 1
    sol(R,C,1)
    print(f"#{tc} {total}")

