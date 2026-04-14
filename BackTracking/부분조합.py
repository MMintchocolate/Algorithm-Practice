arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
n = len(arr)

li = []

def get_sum(start, sum):
    if sum>10:
        return
    if sum == 10:
        print(*li)
        return

    for i in range(start, 10):
        li.append(arr[i])
        get_sum(i+1, sum + arr[i])
        li.pop()
get_sum(0,0)


