def Find(n):
    if boss[n]==n: return n

    result = Find(boss[n])
    boss[n]=result
    return result


def Union(t1,t2):
    a = Find(t1)
    b = Find(t2)

    if a==b : return
    boss[b] = a

T = int(input())

for tc in range(1,T+1):
    boss = [i for i in range(1000)]

    N = int(input())
    val_node = []
    node_x = list(map(int, input().split()))
    node_y = list(map(int, input().split()))
    node = []
    for i in range(N):
        x,y = node_x[i], node_y[i]
        node.append((i,(x,y)))
    E = float(input())
    for i in range(N-1):
        for j in range(i,N):
            dist = (node[i][1][0]-node[j][1][0])**2 + (node[i][1][1]-node[j][1][1])**2
            val = dist*E
            val_node.append((val, i,j))

    val_node.sort()
    cnt = 0
    for val,start,end in val_node:
        if Find(start)==Find(end):continue
        Union(start, end)
        cnt+=val
    print(round(cnt))


