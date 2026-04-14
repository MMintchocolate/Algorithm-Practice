def binary_search(arr,start, end, key, state):
    if start>end: return 0
    mid = (start+end)//2
    if key == arr[mid]:
       return 1
    elif key < arr[mid]:
        if state=='L': return 0
        end = mid-1
        state = 'L'
        return binary_search(arr,start,end, key, state)
    else:
        if state == 'R': return 0
        state = 'R'
        start = mid+1
        return binary_search(arr,start, end, key, state)


T = int(input())

for tc in range(1,T+1):
    cnt = 0
    N,M = map(int, input().split())
    A = list(map(int, input().split()))
    B = list(map(int, input().split()))
    A.sort()
    for i in B:
        state = "first"
        cnt+=binary_search(A,0,len(A)-1, i, state)
    print(f"#{tc} {cnt}")


