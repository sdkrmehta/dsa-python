import heapq

def minStoneSum(piles, k):
    heap = []

    for num in piles:
        heapq.heappush(heap, -num)

    while k > 0:
        n = -heapq.heappop(heap)

        remaining = n - (n // 2)

        heapq.heappush(heap, -remaining)
        k -= 1

    return -sum(heap)

print(minStoneSum(piles = [5, 4, 9], k = 2))
print(minStoneSum(piles = [4, 3, 6, 7], k = 3))