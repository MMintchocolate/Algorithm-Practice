def sol():
    cnt=0
    while arr[0] >= arr[1] or arr[1]>=arr[2]:
        if arr[1]>=arr[2]:
            arr[1]-=1
            if arr[1]<=0:
                cnt = -1
                break
            cnt+=1
        elif arr[0]>=arr[1]:
            arr[0]-=1
            if arr[0]<=0:
                cnt = -1
                break
            cnt+=1
    return cnt

T = int(input())

for tc in range(1,T+1):
    arr = list(map(int, input().split()))
    print(f"#{tc} {sol()}")

