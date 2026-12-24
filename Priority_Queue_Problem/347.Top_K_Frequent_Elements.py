import heapq

def topKFrequent(nums, k):
    count = {}
    heap = []
    ans = []

    for num in nums:
        if num in count:
            count[num] += 1
        else:
            count[num] = 1

    for key, value in count.items():
        heapq.heappush(heap, (-value, key))

    while heap and k > 0:
        freq, char = heapq.heappop(heap)
        ans.append(char)
        k -= 1

    return ans

print(topKFrequent(nums = [1, 1, 1, 2, 2, 3], k = 2))
print(topKFrequent(nums = [1], k = 1))
print(topKFrequent(nums = [1, 2, 1, 2, 1, 2, 3, 1, 3, 2], k = 2))