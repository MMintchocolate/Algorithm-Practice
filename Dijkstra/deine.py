import heapq

MAP = [[0]*6 for i in range(6)]
MAP[0][1] = 15
MAP[0][3] = 22
MAP[1][2] = 5
MAP[2][3] = 6
MAP[2][4] = 2
MAP[3][5] = 7
MAP[4][5] = 1


def dijkstra(start):
    n = len(MAP)
    result = [float('inf')] * n
    result[start] = 0

    q = [(0,start)]

    while q:
        price, now = heapq.heappop(q)
        for i in range(n):
            if result[now] < price: continue

            next_price = MAP[now][i]
            price_sum = price + next_price

            if result[i] > price_sum:
                result[i] = price_sum

                heapq.heappush(q, (price_sum, i))

    return result

result = dijkstra(0)
print(result)