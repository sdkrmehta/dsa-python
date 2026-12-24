from collections import Counter
import heapq

def frequencySort(s):
    count = Counter(s)
    heap = []
    ans = ""

    for key, value in count.items():
        heapq.heappush(heap, (-value, key))

    while heap:
        freq, char = heapq.heappop(heap)
        ans += char * (-freq)

    return ans

print(frequencySort("tree"))
print(frequencySort("cccaaa"))
print(frequencySort("Aabb"))