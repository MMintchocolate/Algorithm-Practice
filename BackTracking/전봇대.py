T = int(input())


def sol(arr):
    cnt = 0
    start = 0
    while start<n:
        for i in range(1,n-start):

            if arr[start][1]>arr[start+i][1]:
                cnt+=1
        start+=1
    return cnt

for tc in range(1,T+1):
    n = int(input())
    arr = []
    for i in range(n):
        a,b = map(int, input().split())
        arr.append((a,b))
    arr.sort(key=lambda x:x[0])
    print(f"#{tc} {sol(arr)}")
