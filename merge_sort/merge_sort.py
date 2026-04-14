def merge_sort(arr):
    if len(arr)==1:
        return arr
    mid = len(arr)//2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    result = merge(left, right)

    return result

def merge(left, right):
    resullt = []
    i,j = 0,0

    while i<len(left) and j<len(right):
        if left[i]<=right[j]:
            resullt.append(left[i])
            i+=1
        else:
            resullt.append(right[j])
            j+=1

    resullt.extend(left[i:])
    resullt.extend(right[j:])

    return resullt

arr = [64, 34, 25, 12, 22, 11, 90]
# 병합정렬!!
sorted_arr = merge_sort(arr)
# 정렬된 결과 출력
print(*sorted_arr)