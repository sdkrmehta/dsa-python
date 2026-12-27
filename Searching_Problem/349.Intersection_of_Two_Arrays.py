class Solution:
    def binary(self, nums, target):
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if target == nums[mid]:
                return True
            elif target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        
        return False

    def intersection(self, nums1, nums2):
        nums2.sort()
        ans = []

        for i in range(len(nums1)):
            val = self.binary(nums2, nums1[i])

            if val is True:
                ans.append(nums1[i])
            else:
                continue

        return list(set(ans))

sol = Solution()
print(sol.intersection(nums1 = [1, 2, 2, 1], nums2 = [2, 2]))