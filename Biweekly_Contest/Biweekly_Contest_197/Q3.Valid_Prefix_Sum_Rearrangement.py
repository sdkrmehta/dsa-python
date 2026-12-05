from collections import Counter
import heapq

def rearrangeArray(nums, k):
    if sum(nums) == k:
        return []

    freq = Counter(nums)

    heap = [(-count, num) for num, count in freq.items()]
    heapq.heapify(heap)

    ans = []
    prefix_sum = 0

    while heap:
        forbidden = k - prefix_sum
        count, num = heapq.heappop(heap)

        if num == forbidden:
            if not heap:
                return []

            count2, num2 = heapq.heappop(heap)
            heapq.heappush(heap, (count, num))
            count, num = count2, num2

        ans.append(num)
        prefix_sum += num
        count += 1
        if count < 0:
            heapq.heappush(heap, (count, num))

    return ans

print(rearrangeArray(nums = [3, 1, 4, 2], k = 5))