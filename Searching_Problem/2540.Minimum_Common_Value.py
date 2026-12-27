class Solution:
    def binary(self, nums, target):
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return True
            elif nums[mid] > target:
                right = mid - 1
            else:
                left = mid + 1

        return False

    def getCommon(self, nums1, nums2):
        for num in nums1:
            if self.binary(nums2, num):
                return num

        return -1

sol = Solution()
print(sol.getCommon(nums1 = [1,2,3], nums2 = [2,4]))