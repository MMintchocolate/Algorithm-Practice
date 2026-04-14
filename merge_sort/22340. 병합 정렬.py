def merge_sort(arr):
    if len(arr) == 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    result = merge(left, right)

    return result


def merge(left, right):
    global cnt
    result = []
    i, j = 0, 0
    if left[-1] > right[-1]:
        cnt += 1
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

T = int(input())

for tc in range(1,T+1):
    cnt = 0
    n = int(input())
    arr = list(map(int, input().split()))
    sorted_arr = merge_sort(arr)
    print(sorted_arr)
    print(f"#{tc} {sorted_arr[n // 2]} {cnt}")