import heapq

def lastStoneWeight(stones):
    heap = []
    for num in stones:
        heapq.heappush(heap, -num)

    while len(heap) > 1:
        x = -heapq.heappop(heap)
        y = -heapq.heappop(heap)
        if x > y:
            heapq.heappush(heap, -(x - y))
        elif x == y:
            pass

    if len(heap) == 0:
        return 0

    return -heap[0]

print(lastStoneWeight(stones = [2, 7, 4, 1, 8, 1]))
print(lastStoneWeight(stones = [1, 1]))
print(lastStoneWeight(stones = [1]))