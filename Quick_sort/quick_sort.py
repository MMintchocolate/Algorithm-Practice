def quick_sort(arr):
    if len(arr) <= 1: return arr

    pivot = arr[len(arr) // 2]

    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x>pivot]

    result = quick_sort(left) + middle + quick_sort(right)
    return result

T = int(input())

for tc in range(1,T+1):
    n = int(input())
    arr = list(map(int, input().split()))
    sorted_arr = quick_sort(arr)
    print(f"#{tc} {sorted_arr[n//2]}")