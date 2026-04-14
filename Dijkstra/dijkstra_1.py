import heapq

arr = [[0]*6 for i in range(6)]
arr[0][1] = 15
arr[0][2] = 17
arr[0][3] = 22
arr[1][2] = 5
arr[2][4] = 2
arr[2][3] = 6
arr[2][5] = 8
arr[3][5] = 7
arr[4][5] = 1


def dijkstra(start):
    n = len(arr)
    result = [float('inf')] * n
    result[start] = 0
    heap = [(0, start)]

    while heap:
        dist, now = heapq.heappop(heap)
        if result[now]<dist: continue

        for i in range(n):
            if arr[now][i]==0: continue

            next_dist = arr[now][i]
            dist_sum = dist + next_dist
            if result[i]>dist_sum:
                result[i] = dist_sum
                heapq.heappush(heap, (dist_sum, i))
    return result

print(*dijkstra(0))
